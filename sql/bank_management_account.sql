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
-- Table structure for table `account`
--

DROP TABLE IF EXISTS `account`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `account` (
  `Account_No` varchar(20) NOT NULL,
  `Cust_ID` int NOT NULL,
  `Balance` decimal(15,2) NOT NULL DEFAULT '0.00',
  `Account_Type` enum('Savings','Current') NOT NULL,
  `Status` enum('Active','Closed') NOT NULL DEFAULT 'Active',
  `Opened_By_Emp` int DEFAULT NULL,
  PRIMARY KEY (`Account_No`),
  KEY `Cust_ID` (`Cust_ID`),
  KEY `Opened_By_Emp` (`Opened_By_Emp`),
  CONSTRAINT `account_ibfk_1` FOREIGN KEY (`Cust_ID`) REFERENCES `customer` (`Cust_ID`),
  CONSTRAINT `account_ibfk_2` FOREIGN KEY (`Opened_By_Emp`) REFERENCES `employee` (`Emp_ID`),
  CONSTRAINT `account_chk_1` CHECK ((`Balance` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `account`
--

LOCK TABLES `account` WRITE;
/*!40000 ALTER TABLE `account` DISABLE KEYS */;
INSERT INTO `account` VALUES ('ACC1000001',1,15000.50,'Savings','Active',NULL),('ACC1000002',2,43500.00,'Current','Active',NULL),('ACC1000003',3,5000.00,'Savings','Active',NULL),('ACC1000004',4,75000.75,'Savings','Active',NULL),('ACC1000005',5,1200.00,'Current','Active',NULL),('ACC1000006',6,50000.00,'Savings','Active',NULL),('ACC1000007',7,8900.25,'Savings','Active',NULL),('ACC1000008',8,39500.00,'Current','Active',NULL),('ACC1000009',9,90000.00,'Savings','Active',NULL),('ACC1000010',10,500.00,'Savings','Closed',NULL),('ACC3183831',12,10000.00,'Savings','Active',NULL),('ACC4671950',14,0.00,'Savings','Active',NULL),('ACC4965348',11,0.00,'Savings','Active',NULL),('ACC9418561',13,5000.00,'Savings','Active',NULL);
/*!40000 ALTER TABLE `account` ENABLE KEYS */;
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
