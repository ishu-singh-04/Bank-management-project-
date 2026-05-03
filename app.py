from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import mysql.connector
import bcrypt
import os
import random
import string
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "securenet_bank_secret_key_2025"

# ─── FILE UPLOAD CONFIG ───────────────────────────────────────────────────────
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'svg'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ─── DB HELPER ────────────────────────────────────────────────────────────────
def get_db():
    """Returns (conn, cursor). Always close both after use."""
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="thor9027",        # <-- apna MySQL password yahan daalein
            database="bank_management",
            connection_timeout=10
        )
        cursor = conn.cursor(dictionary=True)
        return conn, cursor
    except mysql.connector.Error as err:
        print(f"❌ DATABASE CONNECTION ERROR: {err}")
        raise err

# ─── ACCOUNT NUMBER GENERATOR ─────────────────────────────────────────────────
def generate_account_no():
    """Generate unique 10-digit account number like ACC1000001."""
    conn, cursor = get_db()
    try:
        while True:
            acc_no = "ACC" + str(random.randint(1000000, 9999999))
            cursor.execute("SELECT Account_No FROM Account WHERE Account_No = %s", (acc_no,))
            if not cursor.fetchone():
                return acc_no
    finally:
        cursor.close()
        conn.close()

# ─── PASSWORD HELPERS ─────────────────────────────────────────────────────────
def hash_password(plain_text):
    """Returns bcrypt hashed password as string."""
    return bcrypt.hashpw(plain_text.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(plain_text, hashed):
    try:
        return bcrypt.checkpw(plain_text.encode('utf-8'), hashed.encode('utf-8'))
    except Exception:
        return plain_text == hashed

# ══════════════════════════════════════════════════════════════════════════════
#  COMMON ROUTES
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/')
def home():
    if 'logged_in' in session:
        if session.get('user_type') == 'customer':
            return redirect(url_for('customer_dashboard'))
        else:
            return redirect(url_for('employee_dashboard'))
    return render_template('index.html')


@app.route('/logout')
def logout():
    session.clear()
    flash("you are succesfully logout.", "info")
    return redirect(url_for('home'))


# ══════════════════════════════════════════════════════════════════════════════
#  LOGIN ROUTE (Fixed: conn close, bcrypt, session cust_id stored)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/login', methods=['POST'])
def login():
    user_type = request.form.get('user_type')
    user_id   = request.form.get('user_id', '').strip()
    password  = request.form.get('password', '')

    conn, cursor = get_db()
    try:
        if user_type == 'customer':
            # BUG FIX: previously conn was closed before cursor.fetchone in some paths
            # Join Customer + Account on Account_No login
            query = """
                SELECT c.Cust_ID, c.Name, c.Password, a.Account_No
                FROM Customer c
                JOIN Account a ON c.Cust_ID = a.Cust_ID
                WHERE a.Account_No = %s AND a.Status = 'Active'
                LIMIT 1
            """
            cursor.execute(query, (user_id,))
            user = cursor.fetchone()

            # BUG FIX: was comparing plain text — now uses bcrypt
            if user and check_password(password, user['Password']):
                session.clear()
                session['logged_in']   = True
                session['user_type']   = 'customer'
                session['name']        = user['Name']
                session['account_no']  = user['Account_No']
                session['cust_id']     = user['Cust_ID']   # NEW: needed for DB queries
                return redirect(url_for('customer_dashboard'))
            else:
                flash("Invalid Account Number or Password. Please try again.", "danger")
                return redirect(url_for('home'))

        elif user_type == 'employee':
            query = "SELECT Emp_ID, Name, Branch_Code, Role, Password, Is_Verified FROM Employee WHERE Emp_ID = %s"
            cursor.execute(query, (user_id,))
            emp = cursor.fetchone()

            if emp and check_password(password, emp['Password']):
                if not emp['Is_Verified']:
                    flash("your account is not verified yet. Please contact branch admin.", "warning")
                    return redirect(url_for('home'))

                session.clear()
                session['logged_in']   = True
                session['user_type']   = 'employee'
                session['name']        = emp['Name']
                session['emp_id']      = emp['Emp_ID']
                session['branch_code'] = emp['Branch_Code']
                session['role']        = emp['Role']
                return redirect(url_for('employee_dashboard'))
            else:
                flash("Invalid Employee ID or Password.", "danger")
                return redirect(url_for('home'))

    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  BRANCH LOGIN & PORTAL
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/branch_login', methods=['POST'])
def branch_login():
    branch_code = request.form.get('branch_code', '').strip()
    ifsc        = request.form.get('ifsc', '').strip()
    branch_name = request.form.get('branch_name', '').strip()
    password    = request.form.get('password', '')

    conn, cursor = get_db()
    try:
        query = "SELECT Branch_Code, Branch_Name, Admin_Password FROM Branch WHERE Branch_Code = %s AND IFSC = %s"
        cursor.execute(query, (branch_code, ifsc))
        branch = cursor.fetchone()

        if branch and password == branch['Admin_Password']: # Branch admin password
            session.clear()
            session['logged_in'] = True
            session['user_type'] = 'branch_admin'
            session['branch_code'] = branch['Branch_Code']
            session['branch_name'] = branch['Branch_Name']
            return redirect(url_for('branch_portal'))
        else:
            flash("Invalid Branch credentials or Password.", "danger")
            return redirect(url_for('home'))
    finally:
        cursor.close()
        conn.close()

@app.route('/branch_portal')
def branch_portal():
    if 'logged_in' not in session or session.get('user_type') != 'branch_admin':
        return redirect(url_for('home'))
    return render_template('branch_portal.html', branch_name=session['branch_name'], branch_code=session['branch_code'])

@app.route('/employee_register_page')
def employee_register_page():
    return render_template('employee_registration.html')

@app.route('/employee_register_request', methods=['POST'])
def employee_register_request():
    name        = request.form.get('name', '').strip()
    role        = request.form.get('role', 'Teller')
    emp_id_req  = request.form.get('emp_id', '').strip() # Optional or requested ID
    password    = request.form.get('password', '')
    branch_code = request.form.get('branch_code', '').strip()

    if not all([name, role, password, branch_code]):
        flash("fill all the fields.", "danger")
        return redirect(url_for('employee_register_page'))

    hashed_pw = hash_password(password)
    conn, cursor = get_db()
    try:
        # Check if branch exists
        cursor.execute("SELECT Branch_Code FROM Branch WHERE Branch_Code = %s", (branch_code,))
        if not cursor.fetchone():
            flash("Invalid Branch Code.", "danger")
            return redirect(url_for('employee_register_page'))

        cursor.execute("""
            INSERT INTO Employee (Name, Role, Password, Branch_Code, Is_Verified)
            VALUES (%s, %s, %s, %s, 0)
        """, (name, role, hashed_pw, branch_code, ))
        new_id = cursor.lastrowid
        conn.commit()
        flash(f"Registration successful! your Employee ID is: {new_id}. Wait for Admin verification.", "success")
        return redirect(url_for('home'))
    except mysql.connector.Error as e:
        flash(f"Registration failed: {str(e)}", "danger")
        return redirect(url_for('employee_register_page'))
    finally:
        cursor.close()
        conn.close()

@app.route('/admin_dashboard')
def admin_dashboard():
    if 'logged_in' not in session or session.get('user_type') != 'branch_admin':
        return redirect(url_for('home'))
    
    branch_code = session['branch_code']
    conn, cursor = get_db()
    try:
        cursor.execute("SELECT Emp_ID, Name, Role FROM Employee WHERE Branch_Code = %s AND Is_Verified = 0", (branch_code,))
        pending_emps = cursor.fetchall()
        return render_template('admin_dashboard.html', pending_emps=pending_emps)
    finally:
        cursor.close()
        conn.close()

@app.route('/verify_employee/<int:emp_id>', methods=['POST'])
def verify_employee(emp_id):
    if 'logged_in' not in session or session.get('user_type') != 'branch_admin':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401
    
    conn, cursor = get_db()
    try:
        cursor.execute("UPDATE Employee SET Is_Verified = 1 WHERE Emp_ID = %s", (emp_id,))
        conn.commit()
        return jsonify({'success': True, 'message': f'Employee {emp_id} verified successfully.'})
    except mysql.connector.Error as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  CUSTOMER REGISTRATION (NEW: was completely missing in original)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/registration')
def registration():
    return render_template('registration.html')


@app.route('/register', methods=['POST'])
def register():
    """
    NEW ROUTE — original code had no POST handler.
    Inserts Customer row, then Account row atomically.
    Handles KYC file uploads (Photo_Path, Sign_Path) per DB schema.
    """
    name     = request.form.get('name', '').strip()
    phone    = request.form.get('phone', '').strip()
    email    = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '')
    address  = request.form.get('address', '').strip()
    acc_type = request.form.get('account_type', 'Savings')  # Savings / Current

    # Basic validation
    if not all([name, phone, email, password]):
        flash("please fill all required fields .", "danger")
        return redirect(url_for('registration'))

    if len(phone) != 10 or not phone.isdigit():
        flash("Phone number exactly must be 10 digits.", "danger")
        return redirect(url_for('registration'))

    if len(password) < 6:
        flash("Password is min. 6 digits.", "danger")
        return redirect(url_for('registration'))

    # Handle KYC file uploads
    photo_path = None
    sign_path  = None

    photo_file = request.files.get('photo')
    sign_file  = request.files.get('signature')

    if photo_file and photo_file.filename and allowed_file(photo_file.filename):
        filename = secure_filename(f"photo_{email}_{photo_file.filename}")
        photo_path = f"uploads/{filename}"
        photo_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    if sign_file and sign_file.filename and allowed_file(sign_file.filename):
        filename = secure_filename(f"sign_{email}_{sign_file.filename}")
        sign_path = f"uploads/{filename}"
        sign_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    hashed_pw  = hash_password(password)
    account_no = generate_account_no()

    conn, cursor = get_db()
    try:
        # Check duplicate email / phone
        cursor.execute("SELECT Cust_ID FROM Customer WHERE Email = %s OR Phone = %s", (email, phone))
        if cursor.fetchone():
            flash("this email or mobile no. are already registered.", "danger")
            return redirect(url_for('registration'))

        # Insert Customer
        cursor.execute("""
            INSERT INTO Customer (Name, Email, Phone, Password, Address, Photo_Path, Sign_Path)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name, email, phone, hashed_pw, address, photo_path, sign_path))
        cust_id = cursor.lastrowid

        # Insert Account (Initial balance 0)
        cursor.execute("""
            INSERT INTO Account (Account_No, Cust_ID, Balance, Account_Type, Status)
            VALUES (%s, %s, 0.00, %s, 'Active')
        """, (account_no, cust_id, acc_type))

        conn.commit()
        flash(f"Account is successfully created! your Account Number is: {account_no}. Isse note kar lein.", "success")
        return redirect(url_for('home'))

    except mysql.connector.Error as e:
        conn.rollback()
        flash(f"Registration failed: {str(e)}", "danger")
        return redirect(url_for('registration'))
    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  CUSTOMER DASHBOARD (Fixed: real DB data, not hardcoded)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/customer_dashboard')
def customer_dashboard():
    if 'logged_in' not in session or session.get('user_type') != 'customer':
        return redirect(url_for('home'))

    account_no = session['account_no']
    conn, cursor = get_db()
    try:
        # Get account info + balance (was hardcoded ₹45,000 before)
        cursor.execute("""
            SELECT a.Account_No, a.Balance, a.Account_Type, a.Status,
                   c.Name, c.Email, c.Phone
            FROM Account a
            JOIN Customer c ON a.Cust_ID = c.Cust_ID
            WHERE a.Account_No = %s
        """, (account_no,))
        account = cursor.fetchone()

        # Get active loans for this customer
        cursor.execute("""
            SELECT Loan_ID, Loan_Type, Principal_Amount, Outstanding_Bal,
                   EMI_Amount, Interest_Rate, Overdue_Amount, Status
            FROM Loan
            WHERE Cust_ID = %s AND Status = 'Active'
        """, (session['cust_id'],))
        loans = cursor.fetchall()

        # Mini statement — last 10 transactions (was hardcoded before)
        cursor.execute("""
            SELECT Trans_ID, Account_No, Trans_Type, Amount, Date_Time
            FROM Transaction
            WHERE Account_No = %s
            ORDER BY Date_Time DESC
            LIMIT 10
        """, (account_no,))
        transactions = cursor.fetchall()

    finally:
        cursor.close()
        conn.close()

    return render_template('customer_dashboard.html',
                           user_name=session['name'],
                           account=account,
                           loans=loans,
                           transactions=transactions)


# ══════════════════════════════════════════════════════════════════════════════
#  FUND TRANSFER (NEW ROUTE — was completely missing)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/transfer_funds', methods=['POST'])
def transfer_funds():
    """
    NEW ROUTE — original JS just simulated a fake receipt, never hit DB.
    Uses DB transaction (BEGIN/COMMIT) for atomicity per SRS requirement.
    """
    if 'logged_in' not in session or session.get('user_type') != 'customer':
        return jsonify({'success': False, 'message': 'Please login karein.'}), 401

    sender_acc    = session['account_no']
    beneficiary   = request.form.get('beneficiary_acc', '').strip()
    try:
        amount = float(request.form.get('amount', 0))
    except ValueError:
        return jsonify({'success': False, 'message': 'Invalid amount.'}), 400

    if amount <= 0:
        return jsonify({'success': False, 'message': 'Amount 0 se zyada hona chahiye.'}), 400

    if sender_acc == beneficiary:
        return jsonify({'success': False, 'message': 'Apne hi account mein transfer nahi kar sakte.'}), 400

    conn, cursor = get_db()
    try:
        # Check beneficiary exists and is Active
        cursor.execute("SELECT Account_No, Balance, Status FROM Account WHERE Account_No = %s", (beneficiary,))
        ben_acc = cursor.fetchone()
        if not ben_acc:
            return jsonify({'success': False, 'message': 'Beneficiary account number exist nahi karta.'}), 400
        if ben_acc['Status'] != 'Active':
            return jsonify({'success': False, 'message': 'Beneficiary account active nahi hai.'}), 400

        # Check sender balance
        cursor.execute("SELECT Balance FROM Account WHERE Account_No = %s", (sender_acc,))
        sender = cursor.fetchone()
        if not sender or sender['Balance'] < amount:
            return jsonify({'success': False, 'message': 'Insufficient balance.'}), 400

        # Atomic transaction — debit sender, credit beneficiary, insert 2 transaction rows
        conn.autocommit = False

        cursor.execute("UPDATE Account SET Balance = Balance - %s WHERE Account_No = %s", (amount, sender_acc))
        cursor.execute("UPDATE Account SET Balance = Balance + %s WHERE Account_No = %s", (amount, beneficiary))

        now = datetime.now()
        cursor.execute("""
            INSERT INTO Transaction (Account_No, Trans_Type, Amount, Date_Time, Emp_ID)
            VALUES (%s, 'Transfer', %s, %s, NULL)
        """, (sender_acc, amount, now))
        debit_txn_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO Transaction (Account_No, Trans_Type, Amount, Date_Time, Emp_ID)
            VALUES (%s, 'Transfer', %s, %s, NULL)
        """, (beneficiary, amount, now))

        conn.commit()

        return jsonify({
            'success': True,
            'txn_id': f"TRX-{debit_txn_id:06d}",
            'date_time': now.strftime('%d %b %Y, %I:%M %p'),
            'amount': f"{amount:,.2f}",
            'beneficiary': beneficiary
        })

    except mysql.connector.Error as e:
        conn.rollback()
        return jsonify({'success': False, 'message': f'Transaction fail: {str(e)}'}), 500
    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  EMPLOYEE DASHBOARD (Fixed: real DB data)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/employee_dashboard')
def employee_dashboard():
    if 'logged_in' not in session or session.get('user_type') != 'employee':
        return redirect(url_for('home'))

    emp_id = session['emp_id']
    conn, cursor = get_db()
    try:
        # Daily register — today's transactions done by this employee
        cursor.execute("""
            SELECT t.Trans_ID, t.Account_No, t.Trans_Type, t.Amount, t.Date_Time
            FROM Transaction t
            WHERE t.Emp_ID = %s AND DATE(t.Date_Time) = CURDATE()
            ORDER BY t.Date_Time DESC
        """, (emp_id,))
        daily_txns = cursor.fetchall()

        # Daily totals
        cursor.execute("""
            SELECT
                SUM(CASE WHEN Trans_Type = 'Deposit' THEN Amount ELSE 0 END) as total_deposit,
                SUM(CASE WHEN Trans_Type = 'Withdrawal' THEN Amount ELSE 0 END) as total_withdraw
            FROM Transaction
            WHERE Emp_ID = %s AND DATE(Date_Time) = CURDATE()
        """, (emp_id,))
        daily_totals = cursor.fetchone()

    finally:
        cursor.close()
        conn.close()

    return render_template('employee_dashboard.html',
                           emp_name=session['name'],
                           emp_id=emp_id,
                           daily_txns=daily_txns,
                           daily_totals=daily_totals)


# ══════════════════════════════════════════════════════════════════════════════
#  EMPLOYEE: SEARCH ACCOUNT (NEW — was a fake JS-only function before)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/search_account', methods=['GET'])
def search_account():
    """Returns JSON with customer + account + KYC details for employee teller view."""
    if 'logged_in' not in session or session.get('user_type') != 'employee':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    acc_no = request.args.get('acc_no', '').strip()
    if not acc_no:
        return jsonify({'success': False, 'message': 'Account number required hai.'}), 400

    conn, cursor = get_db()
    try:
        cursor.execute("""
            SELECT a.Account_No, a.Balance, a.Account_Type, a.Status,
                   c.Cust_ID, c.Name, c.Email, c.Phone, c.Address,
                   c.Photo_Path, c.Sign_Path
            FROM Account a
            JOIN Customer c ON a.Cust_ID = c.Cust_ID
            WHERE a.Account_No = %s
        """, (acc_no,))
        result = cursor.fetchone()

        if not result:
            return jsonify({'success': False, 'message': 'Account number nahi mila.'}), 404

        # Convert Decimal to float for JSON serialization
        result['Balance'] = float(result['Balance'])
        return jsonify({'success': True, 'data': result})

    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  EMPLOYEE: DEPOSIT / WITHDRAW (NEW — was a JS alert simulation before)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/cash_transaction', methods=['POST'])
def cash_transaction():
    """
    NEW ROUTE — handles offline Deposit & Withdrawal by employee.
    Balance update + Transaction insert in one atomic DB transaction (SRS 3.2.4).
    Emp_ID saved in Transaction row for audit trail.
    """
    if 'logged_in' not in session or session.get('user_type') != 'employee':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    acc_no   = request.form.get('account_no', '').strip()
    txn_type = request.form.get('txn_type', '').strip()   # 'Deposit' or 'Withdrawal'
    emp_id   = session['emp_id']
    try:
        amount = float(request.form.get('amount', 0))
    except ValueError:
        return jsonify({'success': False, 'message': 'Invalid amount.'}), 400

    if txn_type not in ('Deposit', 'Withdrawal'):
        return jsonify({'success': False, 'message': 'Invalid transaction type.'}), 400

    if amount <= 0:
        return jsonify({'success': False, 'message': 'Amount 0 se zyada hona chahiye.'}), 400

    conn, cursor = get_db()
    try:
        cursor.execute("SELECT Balance, Status FROM Account WHERE Account_No = %s", (acc_no,))
        account = cursor.fetchone()
        if not account:
            return jsonify({'success': False, 'message': 'Account nahi mila.'}), 404
        if account['Status'] != 'Active':
            return jsonify({'success': False, 'message': 'Account active nahi hai.'}), 400
        
        current_balance = float(account['Balance'])
        if txn_type == 'Withdrawal' and current_balance < amount:
            return jsonify({'success': False, 'message': f"Insufficient balance. Available: ₹{current_balance:,.2f}"}), 400

        # Atomic update
        conn.autocommit = False
        if txn_type == 'Deposit':
            cursor.execute("UPDATE Account SET Balance = Balance + %s WHERE Account_No = %s", (amount, acc_no))
        else:
            cursor.execute("UPDATE Account SET Balance = Balance - %s WHERE Account_No = %s", (amount, acc_no))

        cursor.execute("""
            INSERT INTO Transaction (Account_No, Trans_Type, Amount, Date_Time, Emp_ID)
            VALUES (%s, %s, %s, NOW(), %s)
        """, (acc_no, txn_type, amount, emp_id))
        txn_id = cursor.lastrowid

        conn.commit()

        # Fetch updated balance
        cursor.execute("SELECT Balance FROM Account WHERE Account_No = %s", (acc_no,))
        new_balance = float(cursor.fetchone()['Balance'])

        return jsonify({
            'success': True,
            'txn_id': f"TRX-{txn_id:06d}",
            'txn_type': txn_type,
            'amount': f"{amount:,.2f}",
            'new_balance': f"{new_balance:,.2f}",
            'date_time': datetime.now().strftime('%d %b %Y, %I:%M %p')
        })

    except mysql.connector.Error as e:
        if conn: conn.rollback()
        return jsonify({'success': False, 'message': f'Transaction fail: {str(e)}'}), 500
    finally:
        if cursor: cursor.close()
        if conn: conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  EMPLOYEE: OPEN NEW ACCOUNT (replaces iframe trick in original)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/employee_register', methods=['POST'])
def employee_register():
    """Employee-side account opening. Same logic as /register but redirects to employee dashboard."""
    if 'logged_in' not in session or session.get('user_type') != 'employee':
        return redirect(url_for('home'))

    emp_id   = session['emp_id']
    name     = request.form.get('name', '').strip()
    phone    = request.form.get('phone', '').strip()
    email    = request.form.get('email', '').strip().lower()
    password = request.form.get('password', '')
    address  = request.form.get('address', '').strip()
    acc_type = request.form.get('account_type', 'Savings')

    if not all([name, phone, email, password]):
        flash("Sabhi required fields fill karein.", "danger")
        return redirect(url_for('employee_dashboard'))

    if len(phone) != 10 or not phone.isdigit():
        flash("Phone number exactly 10 digits hona chahiye.", "danger")
        return redirect(url_for('employee_dashboard'))

    # Handle KYC uploads
    photo_path = None
    sign_path  = None
    photo_file = request.files.get('photo')
    sign_file  = request.files.get('signature')

    if photo_file and photo_file.filename and allowed_file(photo_file.filename):
        filename = secure_filename(f"photo_{email}_{photo_file.filename}")
        photo_path = f"uploads/{filename}"
        photo_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    if sign_file and sign_file.filename and allowed_file(sign_file.filename):
        filename = secure_filename(f"sign_{email}_{sign_file.filename}")
        sign_path = f"uploads/{filename}"
        sign_file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    hashed_pw  = hash_password(password)
    account_no = generate_account_no()

    conn, cursor = get_db()
    try:
        cursor.execute("SELECT Cust_ID FROM Customer WHERE Email = %s OR Phone = %s", (email, phone))
        if cursor.fetchone():
            flash("this Email or Phone number is already registered.", "danger")
            return redirect(url_for('employee_dashboard'))

        cursor.execute("""
            INSERT INTO Customer (Name, Email, Phone, Password, Address, Photo_Path, Sign_Path)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (name, email, phone, hashed_pw, address, photo_path, sign_path))
        cust_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO Account (Account_No, Cust_ID, Balance, Account_Type, Status, Opened_By_Emp)
            VALUES (%s, %s, 0.00, %s, 'Active', %s)
        """, (account_no, cust_id, acc_type, emp_id))

        conn.commit()
        flash(f"New account created! Account No: {account_no} | Customer: {name}", "success")
        return redirect(url_for('employee_dashboard'))

    except mysql.connector.Error as e:
        conn.rollback()
        flash(f"Account creation fail: {str(e)}", "danger")
        return redirect(url_for('employee_dashboard'))
    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════════════════
#  LOAN MANAGEMENT (NEW ROUTES)
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/open_loan', methods=['POST'])
def open_loan():
    """Employee grants a loan to a customer."""
    if 'logged_in' not in session or session.get('user_type') != 'employee':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    acc_no    = request.form.get('account_no', '').strip()
    loan_type = request.form.get('loan_type')
    amount    = float(request.form.get('amount', 0))
    rate      = float(request.form.get('rate', 10.0))
    tenure    = int(request.form.get('tenure', 12))  # months

    if amount <= 0:
        return jsonify({'success': False, 'message': 'Amount valid nahi hai.'}), 400

    conn, cursor = get_db()
    try:
        # Get Cust_ID from Account_No
        cursor.execute("SELECT Cust_ID FROM Account WHERE Account_No = %s", (acc_no,))
        res = cursor.fetchone()
        if not res:
            return jsonify({'success': False, 'message': 'Account nahi mila.'}), 404
        cust_id = res['Cust_ID']

        loan_id = "LOAN" + str(random.randint(100000, 999999))
        emi = (amount + (amount * rate/100 * tenure/12)) / tenure

        conn.autocommit = False
        cursor.execute("""
            INSERT INTO Loan (Loan_ID, Cust_ID, Loan_Type, Principal_Amount, Outstanding_Bal, EMI_Amount, Interest_Rate, Status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 'Active')
        """, (loan_id, cust_id, loan_type, amount, amount, emi, rate))

        # Also credit the loan amount to customer's account
        cursor.execute("UPDATE Account SET Balance = Balance + %s WHERE Account_No = %s", (amount, acc_no))
        cursor.execute("""
            INSERT INTO Transaction (Account_No, Trans_Type, Amount, Date_Time, Emp_ID)
            VALUES (%s, 'Deposit', %s, NOW(), %s)
        """, (acc_no, amount, session['emp_id']))

        conn.commit()
        return jsonify({'success': True, 'loan_id': loan_id, 'emi': f"{emi:,.2f}"})
    except Exception as e:
        conn.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

@app.route('/pay_emi', methods=['POST'])
def pay_emi():
    """Customer pays loan EMI from their balance."""
    if 'logged_in' not in session or session.get('user_type') != 'customer':
        return jsonify({'success': False, 'message': 'Unauthorized'}), 401

    loan_id = request.form.get('loan_id')
    acc_no  = session['account_no']

    conn, cursor = get_db()
    try:
        cursor.execute("SELECT EMI_Amount, Outstanding_Bal FROM Loan WHERE Loan_ID = %s AND Status = 'Active'", (loan_id,))
        loan = cursor.fetchone()
        if not loan:
            return jsonify({'success': False, 'message': 'Loan nahi mila ya active nahi hai.'}), 404

        emi = float(loan['EMI_Amount'])
        outstanding = float(loan['Outstanding_Bal'])

        # Final payment check
        payment = emi if outstanding > emi else outstanding

        cursor.execute("SELECT Balance FROM Account WHERE Account_No = %s", (acc_no,))
        acc = cursor.fetchone()
        if float(acc['Balance']) < payment:
            return jsonify({'success': False, 'message': 'Insufficient balance EMI pay karne ke liye.'}), 400

        conn.autocommit = False
        cursor.execute("UPDATE Account SET Balance = Balance - %s WHERE Account_No = %s", (payment, acc_no))
        cursor.execute("UPDATE Loan SET Outstanding_Bal = Outstanding_Bal - %s WHERE Loan_ID = %s", (payment, loan_id))

        # Check if loan is finished
        if outstanding - payment <= 0:
            cursor.execute("UPDATE Loan SET Status = 'Closed' WHERE Loan_ID = %s", (loan_id,))

        cursor.execute("""
            INSERT INTO Transaction (Account_No, Trans_Type, Amount, Date_Time, Emp_ID)
            VALUES (%s, 'Loan_EMI', %s, NOW(), NULL)
        """, (acc_no, payment))

        conn.commit()
        return jsonify({'success': True, 'message': 'EMI Payment Successful!', 'paid': f"{payment:,.2f}"})
    except Exception as e:
        conn.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
