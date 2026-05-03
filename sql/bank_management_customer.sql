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
-- Table structure for table `customer`
--

DROP TABLE IF EXISTS `customer`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `customer` (
  `Cust_ID` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(100) NOT NULL,
  `Email` varchar(150) NOT NULL,
  `Phone` varchar(15) NOT NULL,
  `Password` varchar(255) NOT NULL,
  `Address` text,
  `Photo_Path` varchar(255) DEFAULT NULL,
  `Sign_Path` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`Cust_ID`),
  UNIQUE KEY `Email` (`Email`),
  UNIQUE KEY `Phone` (`Phone`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `customer`
--

LOCK TABLES `customer` WRITE;
/*!40000 ALTER TABLE `customer` DISABLE KEYS */;
INSERT INTO `customer` VALUES (1,'Aarav Patel','aarav@email.com','9876543210','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','12 MG Road, City','/uploads/photos/c1.jpg','/uploads/signs/s1.jpg'),(2,'Neha Gupta','neha@email.com','9876543211','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','34 Park St, City','/uploads/photos/c2.jpg','/uploads/signs/s2.jpg'),(3,'Rohan Mehta','rohan@email.com','9876543212','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','56 Lake View, City','/uploads/photos/c3.jpg','/uploads/signs/s3.jpg'),(4,'Sneha Joshi','sneha@email.com','9876543213','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','78 Hill Road, City','/uploads/photos/c4.jpg','/uploads/signs/s4.jpg'),(5,'Karan Verma','karan@email.com','9876543214','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','90 Ring Road, City','/uploads/photos/c5.jpg','/uploads/signs/s5.jpg'),(6,'Pooja Tiwari','pooja@email.com','9876543215','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','11 Main St, City','/uploads/photos/c6.jpg','/uploads/signs/s6.jpg'),(7,'Rahul Yadav','rahul@email.com','9876543216','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','22 Cross St, City','/uploads/photos/c7.jpg','/uploads/signs/s7.jpg'),(8,'Anjali Mishra','anjali@email.com','9876543217','[pass1234]','33 Broad St, City','/uploads/photos/c8.jpg','/uploads/signs/s8.jpg'),(9,'Vikram Singh','vikram@email.com','9876543218','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','44 High St, City','/uploads/photos/c9.jpg','/uploads/signs/s9.jpg'),(10,'Kavita Reddy','kavita@email.com','9876543219','$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TgKAqDzVJyV8J8Z8Z8Z8Z8Z8Z8Z8','55 Low St, City','/uploads/photos/c10.jpg','/uploads/signs/s10.jpg'),(11,'Test Customer','test@customer.com','1234567890','$2b$12$0c/clDpmUFQkFkttdS9kr.j.lHjZcS9/dSPZ03IuYKQAcjkNqRlr.','123 Test Street, Test City',NULL,NULL),(12,'shivam singh','shivamsingh@gmail.com','8445123456','$2b$12$dOmjP3zNC.JEU/wfA.UF7ujdp0MesyHbF8fdOd/bfqa0R2MT1UB3y','ram ganga nagar calony','uploads/photo_shivamsinghgmail.com_pwn_kumar_photo.jpg','uploads/sign_shivamsinghgmail.com_pwn_signature.jpg'),(13,'Ishu singh','ishusingh@mjpru.ac.in','9027589565','$2b$12$n0Nj75gKDemJOQn9JF756eNDNNmvEd0z5HpoUfqd2/ymHpNuZLtki','siklapur bareilly','uploads/photo_ishusinghmjpru.ac.in_photo2.jpg','uploads/sign_ishusinghmjpru.ac.in_pwn_signature.jpg'),(14,'jai','jai@gmail.com','9027589564','$2b$12$pyM4ve/HR/jN2S/4ugKQ8.cLWxQFXqSi2LnGGNmEoNb88XKRxfEqK','siklapur','uploads/photo_jaigmail.com_photo2.jpg','uploads/sign_jaigmail.com_pwn_signature.jpg');
/*!40000 ALTER TABLE `customer` ENABLE KEYS */;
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
