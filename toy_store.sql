-- MySQL dump 10.13  Distrib 8.0.41, for Win64 (x86_64)
--
-- Host: localhost    Database: toy_store
-- ------------------------------------------------------
-- Server version	8.1.0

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
-- Table structure for table `order_items`
--

DROP TABLE IF EXISTS `order_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `order_items` (
  `id` int NOT NULL AUTO_INCREMENT,
  `order_id` int NOT NULL,
  `product_article` varchar(20) NOT NULL,
  `quantity` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `order_id` (`order_id`),
  KEY `product_article` (`product_article`),
  CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`id`) ON DELETE CASCADE,
  CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`product_article`) REFERENCES `products` (`article`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `order_items`
--

LOCK TABLES `order_items` WRITE;
/*!40000 ALTER TABLE `order_items` DISABLE KEYS */;
INSERT INTO `order_items` VALUES (1,1,'PMEZMH',2),(2,1,'BPV4MM',2),(4,2,'JVL42J',1),(5,2,'F895RB',1),(7,3,'3XBOTN',10),(8,3,'3L7RCZ',10),(10,4,'S72AM3',5),(11,4,'2G3280',4),(13,5,'MIO8YV',2),(14,5,'UER2QD',2),(16,6,'PMEZMH',2),(17,6,'BPV4MM',2),(19,7,'JVL42J',1),(20,7,'F895RB',1),(22,8,'3XBOTN',10),(23,8,'3L7RCZ',10),(25,9,'S72AM3',5),(26,9,'2G3280',4),(28,10,'MIO8YV',2),(29,10,'UER2QD',2);
/*!40000 ALTER TABLE `order_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `orders`
--

DROP TABLE IF EXISTS `orders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `orders` (
  `id` int NOT NULL AUTO_INCREMENT,
  `order_number` int NOT NULL,
  `order_date` date DEFAULT NULL,
  `delivery_date` date DEFAULT NULL,
  `pickup_point_id` int DEFAULT NULL,
  `client_user_id` int DEFAULT NULL,
  `pickup_code` varchar(50) DEFAULT NULL,
  `status` varchar(50) DEFAULT 'Новый',
  PRIMARY KEY (`id`),
  UNIQUE KEY `order_number` (`order_number`),
  KEY `pickup_point_id` (`pickup_point_id`),
  KEY `client_user_id` (`client_user_id`),
  CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`pickup_point_id`) REFERENCES `pickup_points` (`id`),
  CONSTRAINT `orders_ibfk_2` FOREIGN KEY (`client_user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `orders`
--

LOCK TABLES `orders` WRITE;
/*!40000 ALTER TABLE `orders` DISABLE KEYS */;
INSERT INTO `orders` VALUES (1,1,'2025-02-27','2025-04-20',1,7,'901','Завершен'),(2,2,'2024-09-28','2025-04-21',11,8,'902','Завершен'),(3,3,'2025-03-21','2025-04-22',2,9,'903','Завершен'),(4,4,'2025-02-20','2025-04-23',11,10,'904','Завершен'),(5,5,'2025-03-17','2025-04-24',2,7,'905','Завершен'),(6,6,'2025-03-01','2025-04-25',15,8,'906','Завершен'),(7,7,NULL,'2025-04-26',3,9,'907','Завершен'),(8,8,'2025-03-31','2025-04-27',19,10,'908','Новый'),(9,9,'2025-04-02','2025-04-28',5,9,'909','Новый'),(10,10,'2025-04-03','2025-04-29',19,10,'910','Новый');
/*!40000 ALTER TABLE `orders` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pickup_points`
--

DROP TABLE IF EXISTS `pickup_points`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pickup_points` (
  `id` int NOT NULL AUTO_INCREMENT,
  `address` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `address` (`address`)
) ENGINE=InnoDB AUTO_INCREMENT=37 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pickup_points`
--

LOCK TABLES `pickup_points` WRITE;
/*!40000 ALTER TABLE `pickup_points` DISABLE KEYS */;
INSERT INTO `pickup_points` VALUES (2,'125061, г. Лесной, ул. Подгорная, 8'),(29,'125703, г. Лесной, ул. Партизанская, 49'),(28,'125837, г. Лесной, ул. Шоссейная, 40'),(36,'190949, г. Лесной, ул. Мичурина, 26'),(24,'344288, г. Лесной, ул. Чехова, 1'),(16,'394060, г.Лесной, ул. Фрунзе, 43'),(26,'394242, г. Лесной, ул. Коммунистическая, 43'),(21,'394782, г. Лесной, ул. Чехова, 3'),(4,'400562, г. Лесной, ул. Зеленая, 32'),(11,'410172, г. Лесной, ул. Северная, 13'),(6,'410542, г. Лесной, ул. Светлая, 46'),(17,'410661, г. Лесной, ул. Школьная, 50'),(1,'420151, г. Лесной, ул. Вишневая, 32'),(32,'426030, г. Лесной, ул. Маяковского, 44'),(8,'443890, г. Лесной, ул. Коммунистическая, 1'),(33,'450375, г. Лесной ул. Клубная, 44'),(23,'450558, г. Лесной, ул. Набережная, 30'),(20,'450983, г.Лесной, ул. Комсомольская, 26'),(13,'454311, г.Лесной, ул. Новая, 19'),(22,'603002, г. Лесной, ул. Дзержинского, 28'),(15,'603036, г. Лесной, ул. Садовая, 4'),(9,'603379, г. Лесной, ул. Спортивная, 46'),(10,'603721, г. Лесной, ул. Гоголя, 41'),(25,'614164, г.Лесной, ул. Степная, 30'),(5,'614510, г. Лесной, ул. Маяковского, 47'),(12,'614611, г. Лесной, ул. Молодежная, 50'),(31,'614753, г. Лесной, ул. Полевая, 35'),(7,'620839, г. Лесной, ул. Цветочная, 8'),(30,'625283, г. Лесной, ул. Победы, 46'),(34,'625560, г. Лесной, ул. Некрасова, 12'),(18,'625590, г. Лесной, ул. Коммунистическая, 20'),(19,'625683, г. Лесной, ул. 8 Марта'),(35,'630201, г. Лесной, ул. Комсомольская, 17'),(3,'630370, г. Лесной, ул. Шоссейная, 24'),(14,'660007, г.Лесной, ул. Октябрьская, 19'),(27,'660540, г. Лесной, ул. Солнечная, 25');
/*!40000 ALTER TABLE `pickup_points` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `products`
--

DROP TABLE IF EXISTS `products`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `products` (
  `article` varchar(20) NOT NULL,
  `name` varchar(255) NOT NULL,
  `unit` varchar(50) DEFAULT NULL,
  `price` decimal(10,2) NOT NULL,
  `supplier` varchar(255) DEFAULT NULL,
  `manufacturer` varchar(255) DEFAULT NULL,
  `category` varchar(255) DEFAULT NULL,
  `discount` int DEFAULT '0',
  `stock` int NOT NULL DEFAULT '0',
  `description` text,
  `photo_path` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`article`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `products`
--

LOCK TABLES `products` WRITE;
/*!40000 ALTER TABLE `products` DISABLE KEYS */;
INSERT INTO `products` VALUES ('2G3280','Деревянный игровой набор JUNION Стройплощадка \"Кран-Паркс\" с подъёмным, строительным краном и машинками, 18 предметов, подвижные элементы','шт.',1624.00,'Vinylon','Junion','Игровой набор',9,20,'Игровой набор «Стройплощадка Кран-Паркс Junion» — это большая игрушечная парковка с деревянными машинками и настоящим подъёмным краном, придуманная в Яндексе настоящими родителями.','resources/images/6.JPG'),('3L7RCZ','Игровой набор с деревянными машинками Стройплощадка Кран-Паркс, Junion','шт.',7400.00,'Knauf','Junion','Игровой набор',15,0,'Игровой набор «Стройплощадка Кран-Паркс Junion» — это большая игрушечная парковка с деревянными машинками и настоящим подъёмным краном, придуманная в Яндексе настоящими родителями.','resources/images/6.JPG'),('3XBOTN','Игровой набор Hot Wheels Action Loop Cyclone Challenge Track, с машинкой и удобным хранением, HTK16','шт.',3426.00,'Knauf','BambiniFelici','Игровой набор',10,21,'Игровой набор Hot Wheels Action Loop Cyclone Challenge Track - это уникальная игра, которая позволит вам испытать себя и своих друзей в скорости и ловкости. Этот набор состоит из металлической дорожки с циклоном, которая создает потрясающий эффект и добавляет дополнительную сложность в игру.','resources/images/5.JPG'),('BPV4MM','Конструктор Гарри Поттер Сова Букля 630 деталей совместим с lego harry potter, лего совместимый)','шт.',771.00,'Playbig','ABSпластик','Конструктор',15,26,'Коллекционная модель Букля состоит из множества потрясающих элементов, а также специального механизма внутри. С его помощью можно плавно поднимать-опускать крылья птицы.','resources/images/2.JPG'),('F895RB','Машинка игрушка диско шар светящаяся музыкальная','шт.',368.00,'Knauf','ABSпластик','Машинка',6,7,'Светящаяся музыкальная машина с диско шаром переливается разными цветами, играет ритмичные мелодии, объезжает препятствия и крутится, поэтому с ней точно не будет скучно.','resources/images/4.JPG'),('JVL42J','Музыкальные инструменты для детей, ксилофон, барабаны, развивающие игрушки, игрушки для детей','шт.',2750.00,'Playbig','BambiniFelici','Детский музыкальный инструмент',15,0,'Откройте мир музыки для вашего ребенка с этой уникальной игрушкой! Это многофункциональное музыкальное чудо объединяет в себе всё, что нужно для творческого развития.','resources/images/3.JPG'),('MIO8YV','Музыкальная игрушка интерактивная Пульт, детский прорезыватель для малышей','шт.',305.00,'Vinylon','BambiniFelici','Детский музыкальный инструмент',9,31,'Музыкальная игрушка интерактивная Пульт, детский прорезыватель для малышей','resources/images/9.JPG'),('PMEZMH','Детский игровой набор машинок Щенячий патруль / Dogs mini . 9 героев + 9 инерфионных машинок','шт.',1414.00,'Pikeshop','ABSпластик','Игровой набор',22,50,'Детский набор машинок с героями мультсериала «Щенячий патруль» подойдет как для мальчиков, так и для девочек. В детский набор входит 9 фигурок щенков спасателей.','resources/images/1.JPG'),('S72AM3','Синтезатор детский с микрофоном 61 клавиша','шт.',1749.00,'CHILITOY','Junion','Детский музыкальный инструмент',10,35,'Откройте для ребенка дверь в мир музыки с детским синтезатором! Этот компактный инструмент с микрофоном станет верным другом для юных музыкантов, помогая им развивать творческий потенциал и получать удовольствие от игры.','resources/images/7.JPG'),('UER2QD','Большой набор опытов и экспериментов для детей 14 в 1','шт.',2506.00,'Vinylon','BambiniFelici','Игровой набор',8,27,'Большой набор опытов и экспериментов для детей 14 в 1','resources/images/10.JPG');
/*!40000 ALTER TABLE `products` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `role` varchar(50) NOT NULL,
  `full_name` varchar(255) NOT NULL,
  `login` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `login` (`login`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'Администратор','Ворсин Петр Евгеньевич','94d5ous@gmail.com','uzWC67'),(2,'Администратор','Старикова Елена Павловна','uth4iz@mail.com','2L6KZG'),(3,'Администратор','Одинцов Серафим Артёмович','yzls62@outlook.com','JlFRCZ'),(4,'Менеджер','Михайлюк Анна Вячеславовна','1diph5e@tutanota.com','8ntwUp'),(5,'Менеджер','Ситдикова Елена Анатольевна','tjde7c@yahoo.com','YOyhfR'),(6,'Менеджер','Никифорова Весения Николаевна','wpmrc3do@tutanota.com','RSbvHv'),(7,'Авторизированный клиент','Степанов Михаил Артёмович','5d4zbu@tutanota.com','rwVDh9'),(8,'Авторизированный клиент','Ворсин Петр Евгеньевич','ptec8ym@yahoo.com','LdNyos'),(9,'Авторизированный клиент','Старикова Елена Павловна','1qz4kw@mail.com','gynQMT'),(10,'Авторизированный клиент','Сазонов Руслан Германович','4np6se@mail.com','AtnDjr'),(11,'Администратор','Тестировщиков','test','test');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-06-18  9:42:39
