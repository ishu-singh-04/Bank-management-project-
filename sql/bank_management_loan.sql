-- MySQL dump 10.13  Distrib 8.0.45, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: bank_management
-- ------------------------------------------------------
-- Server version	8.0.45

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `loan`
--

DROP TABLE IF EXISTS `loan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `loan` (
  `Loan_ID` varchar(20) NOT NULL,
  `Cust_ID` int NOT NULL,
  `Loan_Type` enum('Personal','Home','Education','Auto') NOT NULL,
  `Principal_Amount` decimal(15,2) NOT NULL,
  `Outstanding_Bal` decimal(15,2) NOT NULL,
  `EMI_Amount` decimal(15,2) NOT NULL,
  `Interest_Rate` decimal(5,2) NOT NULL,
  `Overdue_Amount` decimal(15,2) DEFAULT '0.00',
  `Status` enum('Active','Closed','Foreclosed') DEFAULT 'Active',
  PRIMARY KEY (`Loan_ID`),
  KEY `Cust_ID` (`Cust_ID`),
  CONSTRAINT `loan_ibfk_1` FOREIGN KEY (`Cust_ID`) REFERENCES `customer` (`Cust_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `loan`
--

LOCK TABLES `loan` WRITE;
/*!40000 ALTER TABLE `loan` DISABLE KEYS */;
INSERT INTO `loan` VALUES ('LN2000001',1,'Home',5000000.00,4800000.00,45000.00,8.50,0.00,'Active'),('LN2000002',3,'Personal',200000.00,150000.00,8500.00,12.00,0.00,'Active'),('LN2000003',4,'Auto',800000.00,750000.00,15000.00,9.00,15000.00,'Active'),('LN2000004',7,'Education',400000.00,0.00,5000.00,7.50,0.00,'Closed'),('LN2000005',9,'Personal',100000.00,90000.00,4500.00,11.50,9000.00,'Active'),('LOAN715672',2,'Personal',5000.00,5000.00,460.42,10.50,0.00,'Active');
/*!40000 ALTER TABLE `loan` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-05-02 11:06:29
