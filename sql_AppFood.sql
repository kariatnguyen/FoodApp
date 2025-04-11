CREATE TABLE `account` (
  `id` int PRIMARY KEY NOT NULL,
  `fullname` nvarchar(255),
  `email` varchar(255),
  `password` text,
  `img` text,
  `phone_number` char(15),
  `type_account` int
);

CREATE TABLE `address` (
  `id` int PRIMARY KEY NOT NULL,
  `id_account` int,
  `detail` text,
  `phone_number` char(15)
);

CREATE TABLE `products` (
  `id` int PRIMARY KEY NOT NULL,
  `id_account` int,
  `id_typeProduct` int,
  `name_product` nvarchar(255),
  `description` text,
  `img1` text,
  `img2` text,
  `img3` text,
  `status` char(10)
);

CREATE TABLE `voucher` (
  `id` int PRIMARY KEY NOT NULL,
  `id_product` int,
  `id_account` int,
  `sale` char(10),
  `type` char(10),
  `start_time` datetime,
  `end_time` datetime,
  `status` char(10)
);

CREATE TABLE `account_to_voucher` (
  `id` int PRIMARY KEY NOT NULL,
  `id_account` int NOT NULL,
  `id_voucher` int NOT NULL
);

CREATE TABLE `type_product` (
  `id` int PRIMARY KEY NOT NULL,
  `name` varchar(255),
  `status` char(10)
);

CREATE TABLE `bill` (
  `id` int PRIMARY KEY NOT NULL,
  `id_product` int,
  `id_account` int,
  `Order_Status` char(10),
  `sale_voucher` char(10),
  `type_voucher` char(10),
  `fullname` nvarchar(255),
  `phone_number` char(20),
  `address_detail` text
);

CREATE TABLE `productReview` (
  `id` int PRIMARY KEY NOT NULL,
  `id_product` int,
  `id_account` int
);

ALTER TABLE `address` ADD FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);

ALTER TABLE `products` ADD FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);

ALTER TABLE `account_to_voucher` ADD FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);

ALTER TABLE `account_to_voucher` ADD FOREIGN KEY (`id_voucher`) REFERENCES `voucher` (`id`);

ALTER TABLE `products` ADD FOREIGN KEY (`id_typeProduct`) REFERENCES `type_product` (`id`);

ALTER TABLE `bill` ADD FOREIGN KEY (`id_product`) REFERENCES `products` (`id`);

ALTER TABLE `bill` ADD FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);

ALTER TABLE `productReview` ADD FOREIGN KEY (`id_product`) REFERENCES `products` (`id`);

ALTER TABLE `productReview` ADD FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);
