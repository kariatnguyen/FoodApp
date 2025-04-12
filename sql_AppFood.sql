-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Máy chủ: 127.0.0.1
-- Thời gian đã tạo: Th4 12, 2025 lúc 10:04 AM
-- Phiên bản máy phục vụ: 10.4.32-MariaDB
-- Phiên bản PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Cơ sở dữ liệu: `appfood`
--

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `account`
--

CREATE TABLE `account` (
  `id` int(11) NOT NULL,
  `fullname` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `password` text DEFAULT NULL,
  `img` text DEFAULT NULL,
  `phone_number` char(15) DEFAULT NULL,
  `type_account` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `account`
--

INSERT INTO `account` (`id`, `fullname`, `email`, `password`, `img`, `phone_number`, `type_account`) VALUES
(1, 'Nguyen Van Hoan', '2', '2', 'img1.jpg', '0912345678', 0),
(2, 'Nguyễn Văn Hoan', '1', '1', 'img2.jpg', '0923456789', 1),
(3, 'Le Van C', '20214044@eaut.edu.vn', '1', 'img3.jpg', '0934567890', 1),
(4, 'Pham Thi D', 'd@gmail.com', 'pass321', 'img4.jpg', '0945678901', 1),
(5, 'Hoang Van E', 'e@gmail.com', 'pass654', 'img5.jpg', '0956789012', 1),
(6, 'Tien Duc', '1@gmail.com', '1', '', '0932295521', 1),
(7, 'Văn Hoan Nguyễn', 'kariatnguyen@gmail.com', '1', '', '0944695263', 1);

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `account_to_voucher`
--

CREATE TABLE `account_to_voucher` (
  `id` int(11) NOT NULL,
  `id_account` int(11) NOT NULL,
  `id_voucher` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `account_to_voucher`
--

INSERT INTO `account_to_voucher` (`id`, `id_account`, `id_voucher`) VALUES
(2, 2, 2),
(4, 2, 3);

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `address`
--

CREATE TABLE `address` (
  `id` int(11) NOT NULL,
  `id_account` int(11) DEFAULT NULL,
  `detail` text DEFAULT NULL,
  `phone_number` char(15) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `address`
--

INSERT INTO `address` (`id`, `id_account`, `detail`, `phone_number`) VALUES
(1, 1, '123 Street, Hanoi1', '0912345678'),
(2, 2, '456 Road, HCM', '0923456789'),
(3, 3, '789 Avenue, Da Nang', '0934567890'),
(4, 4, '101 Street, Hue', '0945678901'),
(5, 5, '112 Road, Can Tho', '0956789012');

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `bill`
--

CREATE TABLE `bill` (
  `id` int(11) NOT NULL,
  `id_product` int(11) DEFAULT NULL,
  `id_account` int(11) DEFAULT NULL,
  `Quantity` int(11) NOT NULL,
  `code` varchar(255) NOT NULL,
  `Order_Status` char(10) DEFAULT NULL,
  `sale_voucher` char(10) DEFAULT NULL,
  `fullname` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL,
  `phone_number` char(20) DEFAULT NULL,
  `address_detail` text DEFAULT NULL,
  `pay_method` char(11) NOT NULL,
  `create_day` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `bill`
--

INSERT INTO `bill` (`id`, `id_product`, `id_account`, `Quantity`, `code`, `Order_Status`, `sale_voucher`, `fullname`, `phone_number`, `address_detail`, `pay_method`, `create_day`) VALUES
(1, 1, 2, 1, 'VN28', 'pickup', '10000', 'Nguyen Van Hoan', '0932295521', 'ads', 'bank', '2025-04-11 10:27:02'),
(2, 2, 2, 3, 'Account:2_ Datetime:2025-03-11 10:27:02', 'shipping', '50000', 'Văn Hoan Nguyễn', '0944695263', 'ads1', 'bank', '2025-03-11 10:27:02'),
(3, 3, 2, 1, 'Account:2_ Datetime:2025-04-11 08:35:36', 'shipping', '50000', 'Văn Hoan Nguyễn', '0944695263', 'ads1', 'bank', '2025-04-11 10:27:02'),
(4, 4, 2, 4, 'Account:2_ Datetime:2025-04-11 08:35:36', 'shipping', '50000', 'Văn Hoan Nguyễn', '0944695263', 'ads1', 'bank', '2025-04-11 10:27:02'),
(5, 5, 2, 4, 'Account:2_ Datetime:2025-05-11 10:27:02', 'shipping', '50000', 'Văn Hoan Nguyễn', '0944695263', 'ads1', 'bank', '2025-05-11 10:27:02'),
(6, 6, 2, 2, '', 'cart', '', 'Nguyễn Văn Hoan', '', '', '0', '2025-04-11 10:27:02');

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `products`
--

CREATE TABLE `products` (
  `id` int(11) NOT NULL,
  `id_account` int(11) DEFAULT NULL,
  `id_typeProduct` int(11) DEFAULT NULL,
  `name_product` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL,
  `price` char(10) NOT NULL,
  `description` text DEFAULT NULL,
  `img` text DEFAULT NULL,
  `status` char(10) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `products`
--

INSERT INTO `products` (`id`, `id_account`, `id_typeProduct`, `name_product`, `price`, `description`, `img`, `status`) VALUES
(1, 1, 1, 'Pizza Hải Sản', '30000', 'Pizza hải sản phô mai béo ngậy', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active'),
(2, 1, 2, 'Burger Bò Nướng', '30000', 'Burger bò nướng sốt đặc biệt', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active'),
(3, 1, 3, 'Sushi Cá Hồi', '30000', 'Sushi tươi với cá hồi nhập khẩu', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active'),
(4, 1, 4, 'Spaghetti Bolognese', '30000', 'Mỳ Ý sốt bò băm đặc trưng', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active'),
(5, 1, 5, 'Salad Trộn Rau Củ', '30000', 'Salad tươi mát với sốt mè rang', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active'),
(6, 1, 6, 'Bánh Mousse Chocolate', '30000', 'Bánh mousse mềm mịn vị chocolate', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active'),
(7, 1, 1, 'Gà Mạnh Hoạch', '100000', 'Gà Mạnh Hoạch', 'https://cdn0104.cdn4s.com/media/ga-ran-chien-gamanhhoachvantrung-com.jpg', 'Active');

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `type_product`
--

CREATE TABLE `type_product` (
  `id` int(11) NOT NULL,
  `name` varchar(255) DEFAULT NULL,
  `status` char(10) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `type_product`
--

INSERT INTO `type_product` (`id`, `name`, `status`) VALUES
(1, 'Pizza', 'Active'),
(2, 'Burger', 'Active'),
(3, 'Sushi', 'Active'),
(4, 'Pasta', 'Active'),
(5, 'Salad', 'Active'),
(6, 'Dessert', 'Active');

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `voucher`
--

CREATE TABLE `voucher` (
  `id` int(11) NOT NULL,
  `sale` char(10) DEFAULT NULL,
  `start_time` datetime DEFAULT NULL,
  `end_time` datetime DEFAULT NULL,
  `status` char(10) DEFAULT NULL,
  `name` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL,
  `descrip` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci DEFAULT NULL,
  `img` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Đang đổ dữ liệu cho bảng `voucher`
--

INSERT INTO `voucher` (`id`, `sale`, `start_time`, `end_time`, `status`, `name`, `descrip`, `img`) VALUES
(1, '1000', '2025-04-01 00:00:00', '2025-04-30 00:00:00', 'Active', 'Giảm 10000đ', 'Giảm 10000đ cho tất cả các loại sản phẩm', 'https://images.immediate.co.uk/production/volatile/sites/2/2017/08/meatballpanbake-243bee9.jpg?quality=90&crop=11px,1611px,5026px,4565px&resize=556,505'),
(2, '20000', '2025-04-01 00:00:00', '2025-04-30 00:00:00', 'Active', 'Giảm 20000đ', 'Giảm 20000đ cho tất cả các loại sản phẩm', 'https://images.immediate.co.uk/production/volatile/sites/2/2017/08/meatballpanbake-243bee9.jpg?quality=90&crop=11px,1611px,5026px,4565px&resize=556,505'),
(3, '50000', '2025-04-01 00:00:00', '2025-04-30 00:00:00', 'Active', 'Giảm 50000đ', 'Giảm 50000đ cho tất cả các loại sản phẩm', 'https://images.immediate.co.uk/production/volatile/sites/2/2017/08/meatballpanbake-243bee9.jpg?quality=90&crop=11px,1611px,5026px,4565px&resize=556,505');

--
-- Chỉ mục cho các bảng đã đổ
--

--
-- Chỉ mục cho bảng `account`
--
ALTER TABLE `account`
  ADD PRIMARY KEY (`id`);

--
-- Chỉ mục cho bảng `account_to_voucher`
--
ALTER TABLE `account_to_voucher`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id_account` (`id_account`),
  ADD KEY `id_voucher` (`id_voucher`);

--
-- Chỉ mục cho bảng `address`
--
ALTER TABLE `address`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id_account` (`id_account`);

--
-- Chỉ mục cho bảng `bill`
--
ALTER TABLE `bill`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id_product` (`id_product`),
  ADD KEY `id_account` (`id_account`);

--
-- Chỉ mục cho bảng `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`id`),
  ADD KEY `id_account` (`id_account`),
  ADD KEY `id_typeProduct` (`id_typeProduct`);

--
-- Chỉ mục cho bảng `type_product`
--
ALTER TABLE `type_product`
  ADD PRIMARY KEY (`id`);

--
-- Chỉ mục cho bảng `voucher`
--
ALTER TABLE `voucher`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT cho các bảng đã đổ
--

--
-- AUTO_INCREMENT cho bảng `account`
--
ALTER TABLE `account`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT cho bảng `account_to_voucher`
--
ALTER TABLE `account_to_voucher`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT cho bảng `address`
--
ALTER TABLE `address`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT cho bảng `bill`
--
ALTER TABLE `bill`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT cho bảng `products`
--
ALTER TABLE `products`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT cho bảng `type_product`
--
ALTER TABLE `type_product`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT cho bảng `voucher`
--
ALTER TABLE `voucher`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Các ràng buộc cho các bảng đã đổ
--

--
-- Các ràng buộc cho bảng `account_to_voucher`
--
ALTER TABLE `account_to_voucher`
  ADD CONSTRAINT `account_to_voucher_ibfk_1` FOREIGN KEY (`id_account`) REFERENCES `account` (`id`),
  ADD CONSTRAINT `account_to_voucher_ibfk_2` FOREIGN KEY (`id_voucher`) REFERENCES `voucher` (`id`);

--
-- Các ràng buộc cho bảng `address`
--
ALTER TABLE `address`
  ADD CONSTRAINT `address_ibfk_1` FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);

--
-- Các ràng buộc cho bảng `bill`
--
ALTER TABLE `bill`
  ADD CONSTRAINT `bill_ibfk_1` FOREIGN KEY (`id_product`) REFERENCES `products` (`id`),
  ADD CONSTRAINT `bill_ibfk_2` FOREIGN KEY (`id_account`) REFERENCES `account` (`id`);

--
-- Các ràng buộc cho bảng `products`
--
ALTER TABLE `products`
  ADD CONSTRAINT `products_ibfk_1` FOREIGN KEY (`id_account`) REFERENCES `account` (`id`),
  ADD CONSTRAINT `products_ibfk_2` FOREIGN KEY (`id_typeProduct`) REFERENCES `type_product` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
