-- phpMyAdmin SQL Dump
-- version 5.2.2
-- https://www.phpmyadmin.net/
--
-- Хост: localhost
-- Время создания: Окт 24 2026 г., 17:38
-- Версия сервера: 8.4.11-11
-- Версия PHP: 7.4.33

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- База данных: `cn95494_trackerms`
--

-- --------------------------------------------------------

--
-- Структура таблицы `auth_group`
--

CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `auth_group_permissions`
--

CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `auth_permission`
--

CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`)
) ENGINE=InnoDB AUTO_INCREMENT=49 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Сотрудник', 7, 'add_employee'),
(26, 'Can change Сотрудник', 7, 'change_employee'),
(27, 'Can delete Сотрудник', 7, 'delete_employee'),
(28, 'Can view Сотрудник', 7, 'view_employee'),
(29, 'Can add История ставки', 8, 'add_hourlyratehistory'),
(30, 'Can change История ставки', 8, 'change_hourlyratehistory'),
(31, 'Can delete История ставки', 8, 'delete_hourlyratehistory'),
(32, 'Can view История ставки', 8, 'view_hourlyratehistory'),
(33, 'Can add Смена', 9, 'add_shift'),
(34, 'Can change Смена', 9, 'change_shift'),
(35, 'Can delete Смена', 9, 'delete_shift'),
(36, 'Can view Смена', 9, 'view_shift'),
(37, 'Can add Списание', 10, 'add_deduction'),
(38, 'Can change Списание', 10, 'change_deduction'),
(39, 'Can delete Списание', 10, 'delete_deduction'),
(40, 'Can view Списание', 10, 'view_deduction'),
(41, 'Can add Выплата зарплаты', 11, 'add_salarypayment'),
(42, 'Can change Выплата зарплаты', 11, 'change_salarypayment'),
(43, 'Can delete Выплата зарплаты', 11, 'delete_salarypayment'),
(44, 'Can view Выплата зарплаты', 11, 'view_salarypayment'),
(45, 'Can add shift report', 12, 'add_shiftreport'),
(46, 'Can change shift report', 12, 'change_shiftreport'),
(47, 'Can delete shift report', 12, 'delete_shiftreport'),
(48, 'Can view shift report', 12, 'view_shiftreport');

-- --------------------------------------------------------

--
-- Структура таблицы `auth_user`
--

CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$1000000$KeXtK0qexSlil9NuVo6n4H$1Wz4T293c97y1FUg6rFhHCgHey8eUQINTczDCRl87Ks=', '2026-10-01 07:07:09.212015', 1, 'root', 'Виктор', 'Дровняшин', '', 1, 1, '2026-06-04 00:42:22.000000'),
(2, 'pbkdf2_sha256$1000000$n9OITOWyfGKaLtRJg54gLp$Oj5COuqqJocDab7/kiXnw6Gj+Y7MlkKkug7t5DKmFPQ=', '2026-06-09 04:28:54.006076', 0, 'Гриша', 'Григорий', 'Корчемкин', '', 0, 1, '2026-06-04 01:24:25.355027'),
(3, 'pbkdf2_sha256$1000000$WWlTBfEvYdqDnQpZ9s0PJA$hpglNeWvQ7E0n7U2O2cveks+8IpCCHF7SypnSL0BSAE=', NULL, 0, 'Вика', 'Виктория', 'Ревягина', '', 0, 1, '2026-06-04 01:28:11.935418'),
(4, 'pbkdf2_sha256$1000000$c3cqwQPQ0MCSMdlqvr5FwK$J4zVL11Ec4q68forM6cKZCSeDNanRJHu6WesZXTJpm0=', NULL, 0, 'Анна', 'Анна', 'Бахар', '', 0, 1, '2026-06-04 01:29:46.000000'),
(5, 'pbkdf2_sha256$1000000$5EeAv9wLBVrXHbCM43WGRx$oitNbHKvdpaI0RPouI2fAx0AfgZ90DCQupcJOvz+gV8=', '2026-06-04 07:22:14.453185', 0, 'Екатерина', 'Екатерина', 'Свистунова', '', 0, 1, '2026-06-04 01:36:25.645587'),
(6, 'pbkdf2_sha256$1000000$hAmafrocM2Qs2yHt0Em6TB$wA04deUpiK2QBTiCyp2wcqZ0C3ILKTo8kMKpJnuMXqs=', '2026-06-07 11:18:11.847390', 0, 'Андрей', 'Андрей', 'Ротанов', '', 0, 1, '2026-06-04 05:52:18.142238'),
(7, 'pbkdf2_sha256$1000000$SxvY41mEwNVDhyYsKnTxOH$qnaGFtiyfRhDMIs01ZpSehi9RA1BN2494j7Huf3bZwQ=', NULL, 0, 'Наташа', 'Наташа', 'Тутаева', '', 0, 1, '2026-06-04 05:52:51.362099'),
(8, 'pbkdf2_sha256$1000000$AjywxoFvXYFMPmofaka3CR$M5EPYD04yXINtBjpQTlVuku5Ivr58QR9xMGJE/9HkH4=', NULL, 0, 'Илона', 'Илона', 'Рощупкина', '', 0, 1, '2026-06-04 05:53:36.437534'),
(9, 'pbkdf2_sha256$1000000$zRj9rnOH0sTXcYBROuRfxQ$MQCLwhlLS1ybVw+JtTSawSoSnFTqd3DyStP542whAcc=', '2026-06-04 11:26:34.476950', 0, 'Ваня', 'Иван', 'Корчемкин', '', 0, 1, '2026-06-04 05:54:17.883528'),
(10, 'pbkdf2_sha256$1000000$xYZNChVSkyqfdOvQvwUlIk$3CEj1c25Jh1lu2wrlQM/3CIy/TkUl6dw0SHHW7hIHEM=', NULL, 0, 'Макс', 'Максим', 'Максим', '', 0, 1, '2026-06-04 05:54:57.308879'),
(11, 'pbkdf2_sha256$1000000$DbYqPmbBZyIoB5eGT96Umn$t/Z53Wg6C850QQKXEEnaKMqMO8mRu/LY2GS2O/7zMU0=', NULL, 0, 'Слава', 'Слава', 'Слава', '', 0, 1, '2026-06-04 05:55:42.898250'),
(12, 'pbkdf2_sha256$1000000$YmbwU09XHVW2G7iDVOzKGF$gBWywuJ+cMVIBsUE8cJ2X7PxPomhuhacM8VwXJKssZA=', '2026-06-07 10:39:04.617924', 0, 'Света', 'Света', 'Лиханова', '', 0, 1, '2026-06-04 05:56:30.411908'),
(13, 'pbkdf2_sha256$1000000$tW7ywyZoxkO9OWG8jJvYnW$Z6+HDbaBPZnSEJFzNNt22cCtnKlwHRw0tw7HuUdAnQ4=', '2026-06-07 11:22:32.578223', 0, 'Оксана', 'Оксана', 'Леконцева', '', 0, 1, '2026-06-04 05:57:13.822078');

-- --------------------------------------------------------

--
-- Структура таблицы `auth_user_groups`
--

CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `auth_user_user_permissions`
--

CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Структура таблицы `django_admin_log`
--

CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`)
) ;

--
-- Дамп данных таблицы `django_admin_log`
--

INSERT INTO `django_admin_log` (`id`, `action_time`, `object_id`, `object_repr`, `action_flag`, `change_message`, `content_type_id`, `user_id`) VALUES
(1, '2026-06-04 00:50:57.119195', '1', 'root', 2, '[{\"added\": {\"name\": \"\\u0421\\u043e\\u0442\\u0440\\u0443\\u0434\\u043d\\u0438\\u043a\", \"object\": \"\\u0418\\u0432\\u0430\\u043d\\u043e\\u0432 \\u0418\\u0432\\u0430\\u043d\"}}]', 4, 1),
(2, '2026-06-04 01:16:51.658932', '1', 'Иванов Иван - 2026-06-04', 3, '', 9, 1),
(3, '2026-06-04 01:17:22.099799', '3', 'Иванов Иван - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(4, '2026-06-04 01:18:38.253651', '3', 'Иванов Иван - 2026-06-03', 3, '', 9, 1),
(5, '2026-06-04 01:18:58.733022', '4', 'Иванов Иван - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(6, '2026-06-04 01:20:54.708662', '2', 'Иванов Иван - 2026-06-04', 3, '', 9, 1),
(7, '2026-06-04 01:20:54.708751', '4', 'Иванов Иван - 2026-06-01', 3, '', 9, 1),
(8, '2026-06-04 01:21:41.276278', '1', 'Дровняшин Виктор', 2, '[{\"changed\": {\"fields\": [\"\\u0418\\u043c\\u044f\", \"\\u0424\\u0430\\u043c\\u0438\\u043b\\u0438\\u044f\", \"\\u0422\\u0435\\u043b\\u0435\\u0444\\u043e\\u043d\", \"\\u0422\\u0435\\u043a\\u0443\\u0449\\u0430\\u044f \\u0441\\u0442\\u0430\\u0432\\u043a\\u0430 \\u0432 \\u0447\\u0430\\u0441 (\\u0440\\u0443\\u0431)\"]}}]', 7, 1),
(9, '2026-06-04 01:30:23.868108', '4', 'Анна', 2, '[{\"changed\": {\"name\": \"\\u0421\\u043e\\u0442\\u0440\\u0443\\u0434\\u043d\\u0438\\u043a\", \"object\": \"\\u0411\\u0430\\u0445\\u0430\\u0440 \\u0410\\u043d\\u043d\\u0430\", \"fields\": [\"\\u0422\\u0435\\u043a\\u0443\\u0449\\u0430\\u044f \\u0441\\u0442\\u0430\\u0432\\u043a\\u0430 \\u0432 \\u0447\\u0430\\u0441 (\\u0440\\u0443\\u0431)\"]}}]', 4, 1),
(10, '2026-06-04 01:30:36.637567', '1', 'Дровняшин Виктор - 350.00 ₽/час (с 2026-06-04)', 3, '', 8, 1),
(11, '2026-06-04 02:24:41.894332', '7', 'Свистунова Екатерина - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(12, '2026-06-04 02:28:15.014651', '7', 'Свистунова Екатерина - 2026-06-03', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(13, '2026-06-04 02:36:38.461095', '9', 'Дровняшин Виктор - 2026-05-21', 1, '[{\"added\": {}}]', 9, 1),
(14, '2026-06-04 05:50:40.944909', '10', 'Бахар Анна - 2026-06-04', 3, '', 9, 1),
(15, '2026-06-04 05:50:40.944969', '8', 'Дровняшин Виктор - 2026-06-04', 3, '', 9, 1),
(16, '2026-06-04 05:50:40.944992', '6', 'Бахар Анна - 2026-06-04', 3, '', 9, 1),
(17, '2026-06-04 05:50:40.945012', '5', 'Ревягина Виктория - 2026-06-04', 3, '', 9, 1),
(18, '2026-06-04 05:50:40.945032', '7', 'Свистунова Екатерина - 2026-06-03', 3, '', 9, 1),
(19, '2026-06-04 05:50:40.945053', '9', 'Дровняшин Виктор - 2026-05-21', 3, '', 9, 1),
(20, '2026-06-04 06:00:17.831740', '11', 'Бахар Анна - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(21, '2026-06-04 06:00:53.645741', '12', 'Ротанов Андрей - 2026-06-04', 1, '[{\"added\": {}}]', 9, 1),
(22, '2026-06-04 06:01:15.555195', '13', 'Ротанов Андрей - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(23, '2026-06-04 06:01:51.843667', '14', 'Дровняшин Виктор - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(24, '2026-06-04 06:02:08.880911', '15', 'Рощупкина Илона - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(25, '2026-06-04 06:02:34.695271', '16', 'Слава Слава - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(26, '2026-06-04 06:02:55.379808', '17', 'Корчемкин Григорий - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(27, '2026-06-04 06:03:15.120637', '18', 'Корчемкин Иван - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(28, '2026-06-04 06:03:49.806865', '19', 'Лиханова Света - 2026-06-01', 1, '[{\"added\": {}}]', 9, 1),
(29, '2026-06-04 06:04:11.621539', '20', 'Ротанов Андрей - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(30, '2026-06-04 06:04:32.475017', '21', 'Ротанов Андрей - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(31, '2026-06-04 06:05:05.911908', '22', 'Тутаева Наташа - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(32, '2026-06-04 06:17:36.342045', '13', 'Ротанов Андрей - 2026-06-02', 3, '', 9, 1),
(33, '2026-06-04 06:17:47.954532', '12', 'Ротанов Андрей - 2026-06-01', 2, '[{\"changed\": {\"fields\": [\"\\u0414\\u0430\\u0442\\u0430\"]}}]', 9, 1),
(34, '2026-06-04 06:18:31.683464', '23', 'Рощупкина Илона - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(35, '2026-06-04 06:18:55.003164', '24', 'Корчемкин Григорий - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(36, '2026-06-04 06:19:17.842865', '25', 'Корчемкин Григорий - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(37, '2026-06-04 06:20:00.290511', '26', 'Лиханова Света - 2026-06-02', 1, '[{\"added\": {}}]', 9, 1),
(38, '2026-06-04 06:20:35.859286', '27', 'Рощупкина Илона - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(39, '2026-06-04 06:20:58.300672', '28', 'Дровняшин Виктор - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(40, '2026-06-04 06:21:21.894882', '29', 'Корчемкин Иван - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(41, '2026-06-04 06:21:51.222856', '30', 'Свистунова Екатерина - 2026-06-03', 1, '[{\"added\": {}}]', 9, 1),
(42, '2026-06-05 01:59:27.097636', '31', 'Бахар Анна - 2026-06-04', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(43, '2026-06-05 02:00:30.450350', '31', 'Бахар Анна - 2026-06-04', 2, '[{\"changed\": {\"fields\": [\"\\u0414\\u0430\\u0442\\u0430 \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\"]}}]', 9, 1),
(44, '2026-06-05 02:00:44.939705', '32', 'Дровняшин Виктор - 2026-06-04', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\"]}}]', 9, 1),
(45, '2026-06-05 02:00:51.982410', '32', 'Дровняшин Виктор - 2026-06-04', 2, '[{\"changed\": {\"fields\": [\"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(46, '2026-06-05 02:01:03.091746', '33', 'Ревягина Виктория - 2026-06-04', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(47, '2026-06-05 02:01:17.182828', '34', 'Свистунова Екатерина - 2026-06-04', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(48, '2026-06-06 05:31:33.748912', '43', 'Тутаева Наташа - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043d\\u0430\\u0447\\u0430\\u043b\\u0430\"]}}]', 9, 1),
(49, '2026-06-06 07:09:36.194510', '44', 'Корчемкин Григорий - 2026-06-06', 3, '', 9, 1),
(50, '2026-06-06 07:10:34.608013', '43', 'Тутаева Наташа - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(51, '2026-06-06 07:10:54.009720', '42', 'Рощупкина Илона - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0414\\u0430\\u0442\\u0430 \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(52, '2026-06-06 07:11:05.943037', '41', 'Ревягина Виктория - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0414\\u0430\\u0442\\u0430 \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(53, '2026-06-06 07:11:20.360377', '40', 'Лиханова Света - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(54, '2026-06-06 07:11:30.590465', '39', 'Бахар Анна - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(55, '2026-06-06 15:51:21.640195', '40', 'Лиханова Света - 2026-06-06', 2, '[{\"changed\": {\"fields\": [\"\\u0412\\u0440\\u0435\\u043c\\u044f \\u043e\\u043a\\u043e\\u043d\\u0447\\u0430\\u043d\\u0438\\u044f\", \"\\u0421\\u043c\\u0435\\u043d\\u0430 \\u0437\\u0430\\u043a\\u0440\\u044b\\u0442\\u0430\"]}}]', 9, 1),
(56, '2026-06-07 10:33:13.747488', '50', 'Максим Максим - 2026-06-06', 1, '[{\"added\": {}}]', 9, 1),
(57, '2026-06-07 10:34:18.667793', '50', 'Максим Максим - 2026-06-06', 3, '', 9, 1),
(58, '2026-06-08 17:39:31.452591', '54', 'Бахар Анна - 2026-06-09', 3, '', 9, 1),
(59, '2026-06-08 17:45:21.117002', '57', 'Дровняшин Виктор - 2026-06-09', 3, '', 9, 1),
(60, '2026-06-08 17:45:21.117067', '56', 'Бахар Анна - 2026-06-09', 3, '', 9, 1),
(61, '2026-06-08 17:45:21.117094', '55', 'Бахар Анна - 2026-06-09', 3, '', 9, 1);

-- --------------------------------------------------------

--
-- Структура таблицы `django_content_type`
--

CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(7, 'employees', 'employee'),
(8, 'employees', 'hourlyratehistory'),
(10, 'payroll', 'deduction'),
(11, 'payroll', 'salarypayment'),
(6, 'sessions', 'session'),
(9, 'shifts', 'shift'),
(12, 'shifts', 'shiftreport');

-- --------------------------------------------------------

--
-- Структура таблицы `django_migrations`
--

CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-06-04 00:41:22.693823'),
(2, 'auth', '0001_initial', '2026-06-04 00:41:22.991038'),
(3, 'admin', '0001_initial', '2026-06-04 00:41:23.052317'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-06-04 00:41:23.057854'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-06-04 00:41:23.062463'),
(6, 'contenttypes', '0002_remove_content_type_name', '2026-06-04 00:41:23.112315'),
(7, 'auth', '0002_alter_permission_name_max_length', '2026-06-04 00:41:23.136109'),
(8, 'auth', '0003_alter_user_email_max_length', '2026-06-04 00:41:23.152252'),
(9, 'auth', '0004_alter_user_username_opts', '2026-06-04 00:41:23.157345'),
(10, 'auth', '0005_alter_user_last_login_null', '2026-06-04 00:41:23.182013'),
(11, 'auth', '0006_require_contenttypes_0002', '2026-06-04 00:41:23.182832'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2026-06-04 00:41:23.187659'),
(13, 'auth', '0008_alter_user_username_max_length', '2026-06-04 00:41:23.216154'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2026-06-04 00:41:23.246038'),
(15, 'auth', '0010_alter_group_name_max_length', '2026-06-04 00:41:23.259309'),
(16, 'auth', '0011_update_proxy_permissions', '2026-06-04 00:41:23.264454'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2026-06-04 00:41:23.289559'),
(18, 'employees', '0001_initial', '2026-06-04 00:41:23.321856'),
(19, 'employees', '0002_alter_employee_email_alter_employee_hourly_rate_and_more', '2026-06-04 00:41:23.446927'),
(20, 'employees', '0003_employee_calendar_days_alter_employee_is_admin_and_more', '2026-06-04 00:41:23.496865'),
(21, 'payroll', '0001_initial', '2026-06-04 00:41:23.664925'),
(22, 'payroll', '0002_alter_deduction_type', '2026-06-04 00:41:23.670651'),
(23, 'sessions', '0001_initial', '2026-06-04 00:41:23.694557'),
(24, 'shifts', '0001_initial', '2026-06-04 00:41:23.731705'),
(25, 'shifts', '0002_shift_hourly_rate_at_time_alter_shift_date', '2026-06-04 00:41:23.758521'),
(26, 'shifts', '0003_shift_earnings_cached_shift_hours_cached', '2026-06-04 00:41:23.805601'),
(27, 'shifts', '0004_shiftreport', '2026-06-04 09:17:50.838835'),
(28, 'shifts', '0005_alter_shiftreport_options_shift_end_date_and_more', '2026-06-05 01:54:20.355466'),
(29, 'shifts', '0006_alter_shiftreport_data', '2026-06-05 03:23:06.317515'),
(30, 'employees', '0004_remove_employee_calendar_days', '2026-06-07 09:50:10.534867'),
(31, 'payroll', '0003_alter_deduction_type', '2026-06-07 09:50:10.549716');

-- --------------------------------------------------------

--
-- Структура таблицы `django_session`
--

CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('0hk0fk82d1g2vgpww6j608idlzn1lb9m', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1waQB4:XyGMjm92QYNpm4HXe4UPRx6pYR8Z2PXUW9V_7SAGqas', '2026-07-03 03:45:58.864855'),
('0wanwnc4nph0lxdfy1d4kyabhqhfqcl4', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wZfYT:ZO9zbirpf1PTTycKiMaXf6Px2a86X_RLLTbEomhoiKE', '2026-07-01 01:59:01.939302'),
('28o5gjlv0iwnqpvzcfrghxia8rpnzw3h', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1xCAsn:cgmP3TSObjZ6gkcfRwkBw5QOmC9GZl9oFNxWRlZe2Us', '2026-10-15 07:07:09.213500'),
('2tst4yrruc2hiypmf9x449o4r4gh4zpz', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wbXn6:4ElO7kmLL8Kmu8slp72JUmPPphvB5JKGj2UrQ1vPfaU', '2026-07-06 06:05:52.412659'),
('3guk5lqqz2derysxkfmruob2j53rh2i9', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wV5Fa:8WTAtSMKH7vAjRs_ckm0T9MG4Ay7ccIVACoKrdIu7N4', '2026-06-18 10:24:34.236568'),
('4klhczgjcqj5yd5fe57uvc4kieap5z29', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wb9qO:QNf5DqZ8bCswQIKmJfrZSFRgsG9kGZhegeuE34MONrs', '2026-07-05 04:31:40.097242'),
('cylc3dbzw9i2zncjp3d8eep0toc8zpx2', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wWpR1:j_-D0cs-5zoIjBgCzX9lh1E3WCuRQvnRTvi8_T5f9D4', '2026-06-23 05:55:35.186367'),
('f9vyxx64pudkr4lc8qanbsgmb4f5e8kd', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wVWvl:Dv1RfH_RKmXojfrgum-oKxXhAuUOVtj_w3TqsHyskBs', '2026-06-19 15:57:57.384993'),
('g5r6nwfs5xdq8igtb3xt77wghppbx60l', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wWCkr:1yx1WbzX50UH-JxIp8qKxJakBbjwSShWfSdLIZXUNhY', '2026-06-21 12:37:29.175955'),
('gdqak18ccz22nokfqxz4aksusm9i19nm', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wV2Xj:YXeiSWAS6HRBxQQyW6M3ilFvCU6k_A58oXweydon6zc', '2026-06-18 07:31:07.220321'),
('hr202583olxjx1r6xerv9aem9jtd86h9', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wVseR:stcvAolFcLwXgBb10i_A2qreG25Ui8HD90zuRqyc14U', '2026-06-20 15:09:31.489961'),
('i7kpw4fnirugg7yelk3aa1cuq6qbvop1', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wi3Bd:wojqUjwas-Mcb3KTkveLp93ZbvJwnaKwoPrXZ9PQRlA', '2026-07-24 04:50:05.233981'),
('mfmkfe0dyk3a4684viw8kzwevr6yjtds', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wcNhd:wCQJ0tO9EiPt6x1lMeu75meIe8iXoW-k1S-wtlQdm5I', '2026-07-08 13:31:41.443677'),
('n7wkyqsztws6lctpbyxi67tl6cdahcba', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wVtHw:7T4z12bh86eWNxWP8BXH5ZU0WtZXggwspMfIpTK7X_Q', '2026-06-20 15:50:20.163378'),
('qtpoout3s0re9lv3tqdmqh58vu7mw3gj', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wX7z5:QlHP8Ss3tvbu4uRLGha5TnbYnzO2QW6ugYN26BwO7lE', '2026-06-24 01:43:59.541104'),
('rfun95qepruzquxkis6kzj1qf18e816o', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wddPH:3l19E_mlPjULtjJHpmGvsx0EGViUMZm5Sx4KEu6xwqc', '2026-07-12 00:29:55.697934'),
('sx7dyfp4lqfkcmyu8fv7ignfemgyb97y', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wZMOQ:MQV6vfkLVzQDLL2bGhdcM5qJId0a11d6HQ1v8afm-O0', '2026-06-30 05:31:22.500124'),
('tm3vudbwy5kzvcg5dx9uo4qb0co2om0w', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wV439:a4PzNZjDqnhVd3jtvZ5h2YVzV9eSRywXz54P357FUBg', '2026-06-18 09:07:39.078222'),
('u5kzr8it9n9gi8305sp9baxjyj1xwvaz', '.eJxVjEEOgjAQRe_StWkoLTPg0j1naKbTqUUNTSisjHcXEha6fe_9_1aetjX7rcrip6iuyrTq8gsD8VPmw8QHzfeiuczrMgV9JPq0VY8lyut2tn8HmWre1wM4Rw2C7WLfUmoDi6CknXRo2UKDRhBDQgQGYTM4jGBs3zFBEzGozxf3bje7:1wV3N3:RuCAegbeoMxEuIjXHq7rI6x4s7VX00-g6HW4M5Shqk8', '2026-06-18 08:24:09.359644'),
('xpik52lsiwmpxc8o7emq8x89exziixuy', '.eJxVjDsOwjAQRO_iGlmxk_WHkj5nsNa7Dg4gW4qTCnF3EikFFNPMezNvEXBbc9haWsLM4iqUuPx2EemZygH4geVeJdWyLnOUhyJP2uRYOb1up_t3kLHlfQ3sPSjniFyvkmNPkyaFYIbUM8Dg2BhrDUysEzoNGruo9ljFNnaE4vMF2Ns31w:1wbXn5:M4qRY9nuGRASjQnjzoP3HGd5Kei5sdwoD-YCazLYDnc', '2026-07-06 06:05:51.039539');

-- --------------------------------------------------------

--
-- Структура таблицы `employees_employee`
--

CREATE TABLE IF NOT EXISTS `employees_employee` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `first_name` varchar(50) NOT NULL,
  `last_name` varchar(50) NOT NULL,
  `hourly_rate` decimal(8,2) NOT NULL,
  `is_manager` tinyint(1) NOT NULL,
  `is_admin` tinyint(1) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `email` varchar(254) DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `employees_employee`
--

INSERT INTO `employees_employee` (`id`, `first_name`, `last_name`, `hourly_rate`, `is_manager`, `is_admin`, `phone`, `email`, `created_at`, `user_id`) VALUES
(1, 'Виктор', 'Дровняшин', 360.00, 1, 1, '+79999999999', NULL, '2026-06-04 00:50:57.116311', 1),
(2, 'Григорий', 'Корчемкин', 330.00, 0, 0, '+79135602893', NULL, '2026-06-04 01:24:25.758005', 2),
(3, 'Виктория', 'Ревягина', 320.00, 0, 0, '89836927753', NULL, '2026-06-04 01:28:12.368280', 3),
(4, 'Анна', 'Бахар', 130.00, 0, 0, NULL, NULL, '2026-06-04 01:29:46.664231', 4),
(5, 'Екатерина', 'Свистунова', 240.00, 1, 0, NULL, NULL, '2026-06-04 01:36:26.118482', 5),
(6, 'Андрей', 'Ротанов', 310.00, 0, 0, NULL, NULL, '2026-06-04 05:52:18.607994', 6),
(7, 'Наташа', 'Тутаева', 310.00, 0, 0, NULL, NULL, '2026-06-04 05:52:51.908577', 7),
(8, 'Илона', 'Рощупкина', 320.00, 0, 0, NULL, NULL, '2026-06-04 05:53:36.967262', 8),
(9, 'Иван', 'Корчемкин', 320.00, 0, 0, NULL, NULL, '2026-06-04 05:54:18.339916', 9),
(10, 'Максим', 'Максим', 300.00, 0, 0, NULL, NULL, '2026-06-04 05:54:57.939659', 10),
(11, 'Слава', 'Слава', 320.00, 0, 0, NULL, NULL, '2026-06-04 05:55:43.370431', 11),
(12, 'Света', 'Лиханова', 210.00, 1, 0, NULL, NULL, '2026-06-04 05:56:30.888506', 12),
(13, 'Оксана', 'Леконцева', 0.00, 1, 1, NULL, NULL, '2026-06-04 05:57:15.680622', 13);

-- --------------------------------------------------------

--
-- Структура таблицы `employees_hourlyratehistory`
--

CREATE TABLE IF NOT EXISTS `employees_hourlyratehistory` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `hourly_rate` decimal(8,2) NOT NULL,
  `date` date NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `changed_by_id` int DEFAULT NULL,
  `employee_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `employees_hourlyrate_changed_by_id_1529375f_fk_auth_user` (`changed_by_id`),
  KEY `employees_hourlyrate_employee_id_5627a728_fk_employees` (`employee_id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `employees_hourlyratehistory`
--

INSERT INTO `employees_hourlyratehistory` (`id`, `hourly_rate`, `date`, `created_at`, `changed_by_id`, `employee_id`) VALUES
(2, 360.00, '2026-06-07', '2026-06-07 12:43:51.362539', 1, 1),
(3, 130.00, '2026-06-09', '2026-06-09 05:55:55.213543', 1, 4);

-- --------------------------------------------------------

--
-- Структура таблицы `payroll_deduction`
--

CREATE TABLE IF NOT EXISTS `payroll_deduction` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `amount` decimal(8,2) NOT NULL,
  `type` varchar(20) NOT NULL,
  `description` longtext NOT NULL,
  `created_date` date NOT NULL,
  `month` int NOT NULL,
  `year` int NOT NULL,
  `employee_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `payroll_deduction_employee_id_30f29361_fk_employees_employee_id` (`employee_id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `payroll_deduction`
--

INSERT INTO `payroll_deduction` (`id`, `amount`, `type`, `description`, `created_date`, `month`, `year`, `employee_id`) VALUES
(2, 5000.00, 'advance', '', '2026-06-05', 6, 2026, 1),
(3, 356.00, 'penalty', 'ролл', '2026-06-05', 6, 2026, 4);

-- --------------------------------------------------------

--
-- Структура таблицы `payroll_salarypayment`
--

CREATE TABLE IF NOT EXISTS `payroll_salarypayment` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `month` int NOT NULL,
  `year` int NOT NULL,
  `total_earned` decimal(10,2) NOT NULL,
  `total_deductions` decimal(10,2) NOT NULL,
  `net_paid` decimal(10,2) NOT NULL,
  `payment_date` datetime(6) NOT NULL,
  `employee_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `payroll_salarypayment_employee_id_year_month_82887a95_uniq` (`employee_id`,`year`,`month`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `payroll_salarypayment`
--

INSERT INTO `payroll_salarypayment` (`id`, `month`, `year`, `total_earned`, `total_deductions`, `net_paid`, `payment_date`, `employee_id`) VALUES
(1, 6, 2026, 11160.00, 0.00, 11160.00, '2026-06-05 07:07:15.619528', 6);

-- --------------------------------------------------------

--
-- Структура таблицы `shifts_shift`
--

CREATE TABLE IF NOT EXISTS `shifts_shift` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `start_time` time(6) DEFAULT NULL,
  `end_time` time(6) DEFAULT NULL,
  `is_closed` tinyint(1) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `employee_id` bigint NOT NULL,
  `hourly_rate_at_time` decimal(8,2) DEFAULT NULL,
  `earnings_cached` decimal(10,2) DEFAULT NULL,
  `hours_cached` decimal(8,2) DEFAULT NULL,
  `end_date` date DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `shifts_shift_employee_id_26a8918a_fk_employees_employee_id` (`employee_id`)
) ENGINE=InnoDB AUTO_INCREMENT=74 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `shifts_shift`
--

INSERT INTO `shifts_shift` (`id`, `date`, `start_time`, `end_time`, `is_closed`, `created_at`, `employee_id`, `hourly_rate_at_time`, `earnings_cached`, `hours_cached`, `end_date`) VALUES
(11, '2026-06-01', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:00:17.828509', 4, 310.00, 3720.00, 12.00, NULL),
(12, '2026-06-01', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:00:53.639218', 6, 310.00, 3720.00, 12.00, NULL),
(14, '2026-06-01', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:01:51.828856', 1, 350.00, 4200.00, 12.00, NULL),
(15, '2026-06-01', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:02:08.875944', 8, 320.00, 3840.00, 12.00, NULL),
(16, '2026-06-01', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:02:34.691628', 11, 320.00, 3840.00, 12.00, NULL),
(17, '2026-06-01', '11:00:00.000000', '15:00:00.000000', 1, '2026-06-04 06:02:55.376058', 2, 330.00, 1320.00, 4.00, NULL),
(18, '2026-06-01', '16:00:00.000000', '22:00:00.000000', 1, '2026-06-04 06:03:15.116052', 9, 320.00, 1920.00, 6.00, NULL),
(19, '2026-06-01', '11:00:00.000000', '23:59:00.000000', 1, '2026-06-04 06:03:49.801654', 12, 210.00, 2730.00, 13.00, NULL),
(20, '2026-06-02', '10:55:00.000000', '23:00:00.000000', 1, '2026-06-04 06:04:11.617242', 6, 310.00, 3720.00, 12.00, NULL),
(21, '2026-06-03', '11:05:00.000000', '23:00:00.000000', 1, '2026-06-04 06:04:32.469583', 6, 310.00, 3720.00, 12.00, NULL),
(22, '2026-06-02', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:05:05.903052', 7, 310.00, 3720.00, 12.00, NULL),
(23, '2026-06-02', '11:00:00.000000', '23:10:00.000000', 1, '2026-06-04 06:18:31.680464', 8, 320.00, 3840.00, 12.00, NULL),
(24, '2026-06-02', '15:00:00.000000', '17:00:00.000000', 1, '2026-06-04 06:18:54.997663', 2, 330.00, 660.00, 2.00, NULL),
(25, '2026-06-02', '18:00:00.000000', '20:00:00.000000', 1, '2026-06-04 06:19:17.838353', 2, 330.00, 660.00, 2.00, NULL),
(26, '2026-06-02', '11:00:00.000000', '23:46:00.000000', 1, '2026-06-04 06:20:00.282228', 12, 210.00, 2730.00, 13.00, NULL),
(27, '2026-06-03', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:20:35.831590', 8, 320.00, 3840.00, 12.00, NULL),
(28, '2026-06-03', '11:00:00.000000', '23:22:00.000000', 1, '2026-06-04 06:20:58.296590', 1, 350.00, 4375.00, 12.50, NULL),
(29, '2026-06-03', '11:00:00.000000', '23:05:00.000000', 1, '2026-06-04 06:21:21.888479', 9, 320.00, 3840.00, 12.00, NULL),
(30, '2026-06-03', '10:45:00.000000', '23:20:00.000000', 1, '2026-06-04 06:21:51.220100', 5, 240.00, 3000.00, 12.50, NULL),
(31, '2026-06-04', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-04 06:24:22.706221', 4, 310.00, 3720.00, 12.00, '2026-06-04'),
(32, '2026-06-04', '11:00:00.000000', '23:10:00.000000', 1, '2026-06-04 06:24:32.189461', 1, 350.00, 4200.00, 12.00, '2026-06-04'),
(33, '2026-06-04', '11:00:00.000000', '23:10:00.000000', 1, '2026-06-04 06:24:48.173021', 3, 320.00, 3840.00, 12.00, '2026-06-04'),
(34, '2026-06-04', '10:45:00.000000', '23:30:00.000000', 1, '2026-06-04 06:25:20.041667', 5, 240.00, 3120.00, 13.00, '2026-06-04'),
(35, '2026-06-05', '11:00:00.000000', '22:58:00.000000', 1, '2026-06-05 04:50:01.997824', 4, 310.00, 3720.00, 12.00, '2026-06-05'),
(36, '2026-06-05', '11:00:00.000000', '22:58:00.000000', 1, '2026-06-05 04:50:14.567310', 3, 320.00, 3840.00, 12.00, '2026-06-05'),
(37, '2026-06-05', '11:00:00.000000', '22:59:00.000000', 1, '2026-06-05 04:50:22.862708', 7, 310.00, 3720.00, 12.00, '2026-06-05'),
(38, '2026-06-05', '11:00:00.000000', '18:00:00.000000', 1, '2026-06-05 04:50:50.822422', 5, 240.00, 1680.00, 7.00, '2026-06-05'),
(39, '2026-06-06', '11:00:00.000000', '22:50:00.000000', 1, '2026-06-06 05:23:06.098120', 4, 310.00, 3720.00, 12.00, '2026-06-06'),
(40, '2026-06-06', '11:00:00.000000', '23:35:00.000000', 1, '2026-06-06 05:23:22.068635', 12, 210.00, 2625.00, 12.50, '2026-06-06'),
(41, '2026-06-06', '11:00:00.000000', '22:50:00.000000', 1, '2026-06-06 05:23:32.387190', 3, 320.00, 3840.00, 12.00, '2026-06-06'),
(42, '2026-06-06', '11:00:00.000000', '22:50:00.000000', 1, '2026-06-06 05:23:45.420854', 8, 320.00, 3840.00, 12.00, '2026-06-06'),
(43, '2026-06-06', '11:00:00.000000', '22:50:00.000000', 1, '2026-06-06 05:23:57.978295', 7, 310.00, 3720.00, 12.00, '2026-06-06'),
(45, '2026-06-07', '10:45:00.000000', '23:00:00.000000', 1, '2026-06-07 03:49:15.671717', 1, 360.00, 4500.00, 12.50, '2026-06-07'),
(46, '2026-06-07', '10:45:00.000000', '23:00:00.000000', 1, '2026-06-07 03:49:32.677126', 7, 310.00, 3875.00, 12.50, '2026-06-07'),
(47, '2026-06-07', '10:45:00.000000', '23:52:00.000000', 1, '2026-06-07 03:49:46.630473', 12, 210.00, 2730.00, 13.00, '2026-06-07'),
(48, '2026-06-07', '10:45:00.000000', '23:00:00.000000', 1, '2026-06-07 03:49:56.954681', 2, 330.00, 4125.00, 12.50, '2026-06-07'),
(49, '2026-06-07', '10:52:00.000000', '23:00:00.000000', 1, '2026-06-07 03:57:18.784687', 6, 310.00, 3720.00, 12.00, '2026-06-07'),
(51, '2026-06-08', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-08 07:16:46.436505', 1, 360.00, 4320.00, 12.00, '2026-06-08'),
(52, '2026-06-08', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-08 07:16:53.105450', 6, 310.00, 3720.00, 12.00, '2026-06-08'),
(53, '2026-06-08', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-08 07:17:02.044608', 8, 320.00, 3840.00, 12.00, '2026-06-08'),
(58, '2026-06-09', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-09 04:16:30.197124', 1, 360.00, 4320.00, 12.00, '2026-06-09'),
(59, '2026-06-09', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-09 04:16:38.500728', 6, 310.00, 3720.00, 12.00, '2026-06-09'),
(60, '2026-06-09', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-09 04:16:45.093217', 9, 320.00, 3840.00, 12.00, '2026-06-09'),
(61, '2026-06-12', '11:00:00.000000', '23:00:00.000000', 1, '2026-06-12 04:14:52.378609', 4, 130.00, 1560.00, 12.00, '2026-06-12'),
(62, '2026-06-12', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-12 04:15:02.586813', 1, 360.00, 4320.00, 12.00, '2026-06-12'),
(63, '2026-06-12', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-12 04:15:12.499167', 2, 330.00, 11880.00, 36.00, '2026-06-13'),
(64, '2026-06-12', '10:46:00.000000', '00:00:00.000000', 1, '2026-06-12 04:15:22.370407', 12, 210.00, 2730.00, 13.00, '2026-06-13'),
(65, '2026-06-12', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-12 04:15:33.727084', 7, 310.00, 3720.00, 12.00, '2026-06-12'),
(66, '2026-06-15', '11:08:00.000000', '23:15:00.000000', 1, '2026-06-15 04:08:10.739781', 4, 130.00, 1560.00, 12.00, '2026-06-15'),
(67, '2026-06-15', '11:08:00.000000', '23:15:00.000000', 1, '2026-06-15 04:08:16.592558', 9, 320.00, 3840.00, 12.00, '2026-06-15'),
(68, '2026-06-15', '11:08:00.000000', '00:15:00.000000', 1, '2026-06-15 04:08:21.988282', 12, 210.00, 2730.00, 13.00, '2026-06-16'),
(69, '2026-06-15', '11:08:00.000000', '23:15:00.000000', 1, '2026-06-15 04:08:31.947221', 2, 330.00, 3960.00, 12.00, '2026-06-15'),
(70, '2026-06-19', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-19 03:46:20.533645', 1, 360.00, 4320.00, 12.00, '2026-06-19'),
(71, '2026-06-19', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-19 03:46:26.188411', 12, 210.00, 2520.00, 12.00, '2026-06-19'),
(72, '2026-06-19', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-19 03:46:30.770671', 8, 320.00, 3840.00, 12.00, '2026-06-19'),
(73, '2026-06-19', '10:46:00.000000', '23:00:00.000000', 1, '2026-06-19 03:46:33.590317', 7, 310.00, 3720.00, 12.00, '2026-06-19');

-- --------------------------------------------------------

--
-- Структура таблицы `shifts_shiftreport`
--

CREATE TABLE IF NOT EXISTS `shifts_shiftreport` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `revenue` decimal(10,2) NOT NULL,
  `shift_hours` decimal(5,2) NOT NULL,
  `data` json NOT NULL,
  `screenshot` varchar(100) DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  `created_by_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `shifts_shiftreport_created_by_id_0634902a_fk_employees` (`created_by_id`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Дамп данных таблицы `shifts_shiftreport`
--

INSERT INTO `shifts_shiftreport` (`id`, `date`, `revenue`, `shift_hours`, `data`, `screenshot`, `created_at`, `created_by_id`) VALUES
(5, '2026-06-04', 1224.00, 12.00, '{\"employees\": [{\"hours\": 13.0, \"revenue\": 324.73, \"percentage\": 26.5, \"hourly_rate\": 240.0, \"employee_name\": \"Свистунова Екатерина\"}, {\"hours\": 12.0, \"revenue\": 299.76, \"percentage\": 24.5, \"hourly_rate\": 310.0, \"employee_name\": \"Бахар Анна\"}, {\"hours\": 12.0, \"revenue\": 299.76, \"percentage\": 24.5, \"hourly_rate\": 350.0, \"employee_name\": \"Дровняшин Виктор\"}, {\"hours\": 12.0, \"revenue\": 299.76, \"percentage\": 24.5, \"hourly_rate\": 320.0, \"employee_name\": \"Ревягина Виктория\"}], \"total_hours\": 49.0, \"revenue_per_shift\": 299.7551020408163}', '', '2026-06-05 03:31:55.291289', 1),
(6, '2026-06-01', 220654.00, 12.00, '{\"employees\": [{\"hours\": 12.0, \"revenue\": 37826.4, \"percentage\": 17.1, \"hourly_rate\": 310.0, \"employee_name\": \"Бахар Анна\"}, {\"hours\": 12.0, \"revenue\": 37826.4, \"percentage\": 17.1, \"hourly_rate\": 350.0, \"employee_name\": \"Дровняшин Виктор\"}, {\"hours\": 12.0, \"revenue\": 37826.4, \"percentage\": 17.1, \"hourly_rate\": 310.0, \"employee_name\": \"Ротанов Андрей\"}, {\"hours\": 12.0, \"revenue\": 37826.4, \"percentage\": 17.1, \"hourly_rate\": 320.0, \"employee_name\": \"Рощупкина Илона\"}, {\"hours\": 12.0, \"revenue\": 37826.4, \"percentage\": 17.1, \"hourly_rate\": 320.0, \"employee_name\": \"Слава Слава\"}, {\"hours\": 6.0, \"revenue\": 18913.2, \"percentage\": 8.6, \"hourly_rate\": 320.0, \"employee_name\": \"Корчемкин Иван\"}, {\"hours\": 4.0, \"revenue\": 12608.8, \"percentage\": 5.7, \"hourly_rate\": 330.0, \"employee_name\": \"Корчемкин Григорий\"}], \"total_hours\": 70.0, \"revenue_per_shift\": 37826.4}', '', '2026-06-05 03:47:48.350959', 1),
(7, '2026-06-02', 325643.00, 12.00, '{\"employees\": [{\"hours\": 12.0, \"revenue\": 97692.9, \"percentage\": 30.0, \"hourly_rate\": 310.0, \"employee_name\": \"Ротанов Андрей\"}, {\"hours\": 12.0, \"revenue\": 97692.9, \"percentage\": 30.0, \"hourly_rate\": 320.0, \"employee_name\": \"Рощупкина Илона\"}, {\"hours\": 12.0, \"revenue\": 97692.9, \"percentage\": 30.0, \"hourly_rate\": 310.0, \"employee_name\": \"Тутаева Наташа\"}, {\"hours\": 4.0, \"revenue\": 32564.3, \"percentage\": 10.0, \"hourly_rate\": 330.0, \"employee_name\": \"Корчемкин Григорий\"}], \"total_hours\": 40.0, \"revenue_per_shift\": 97692.9}', '', '2026-06-05 04:27:05.459597', 1),
(8, '2026-06-02', 123213.00, 12.00, '{\"employees\": [{\"hours\": 13.0, \"revenue\": 30222.06, \"percentage\": 24.5, \"hourly_rate\": 210.0, \"employee_name\": \"Лиханова Света\"}, {\"hours\": 12.0, \"revenue\": 27897.28, \"percentage\": 22.6, \"hourly_rate\": 310.0, \"employee_name\": \"Ротанов Андрей\"}, {\"hours\": 12.0, \"revenue\": 27897.28, \"percentage\": 22.6, \"hourly_rate\": 320.0, \"employee_name\": \"Рощупкина Илона\"}, {\"hours\": 12.0, \"revenue\": 27897.28, \"percentage\": 22.6, \"hourly_rate\": 310.0, \"employee_name\": \"Тутаева Наташа\"}, {\"hours\": 4.0, \"revenue\": 9299.09, \"percentage\": 7.5, \"hourly_rate\": 330.0, \"employee_name\": \"Корчемкин Григорий\"}], \"total_hours\": 53.0, \"revenue_per_shift\": 27897.283018867925}', '', '2026-06-05 04:28:29.040366', 12),
(9, '2026-06-04', 76568.00, 12.00, '{\"employees\": [{\"hours\": 13.0, \"revenue\": 20313.96, \"percentage\": 26.5, \"hourly_rate\": 240.0, \"employee_name\": \"Свистунова Екатерина\"}, {\"hours\": 12.0, \"revenue\": 18751.35, \"percentage\": 24.5, \"hourly_rate\": 310.0, \"employee_name\": \"Бахар Анна\"}, {\"hours\": 12.0, \"revenue\": 18751.35, \"percentage\": 24.5, \"hourly_rate\": 350.0, \"employee_name\": \"Дровняшин Виктор\"}, {\"hours\": 12.0, \"revenue\": 18751.35, \"percentage\": 24.5, \"hourly_rate\": 320.0, \"employee_name\": \"Ревягина Виктория\"}], \"total_hours\": 49.0, \"revenue_per_shift\": 18751.34693877551}', '', '2026-06-05 07:09:28.964942', 12),
(10, '2026-06-05', 250000.00, 12.00, '{\"employees\": [{\"hours\": 12.0, \"revenue\": 83333.33, \"percentage\": 33.3, \"hourly_rate\": 310.0, \"employee_name\": \"Бахар Анна\"}, {\"hours\": 12.0, \"revenue\": 83333.33, \"percentage\": 33.3, \"hourly_rate\": 320.0, \"employee_name\": \"Ревягина Виктория\"}, {\"hours\": 12.0, \"revenue\": 83333.33, \"percentage\": 33.3, \"hourly_rate\": 310.0, \"employee_name\": \"Тутаева Наташа\"}], \"total_hours\": 36.0, \"revenue_per_shift\": 83333.33333333333}', '', '2026-06-05 15:59:58.225175', 1),
(11, '2026-06-06', 259765.00, 12.00, '{\"employees\": [{\"hours\": 12.0, \"revenue\": 64941.25, \"percentage\": 25.0, \"hourly_rate\": 310.0, \"employee_name\": \"Бахар Анна\"}, {\"hours\": 12.0, \"revenue\": 64941.25, \"percentage\": 25.0, \"hourly_rate\": 320.0, \"employee_name\": \"Ревягина Виктория\"}, {\"hours\": 12.0, \"revenue\": 64941.25, \"percentage\": 25.0, \"hourly_rate\": 320.0, \"employee_name\": \"Рощупкина Илона\"}, {\"hours\": 12.0, \"revenue\": 64941.25, \"percentage\": 25.0, \"hourly_rate\": 310.0, \"employee_name\": \"Тутаева Наташа\"}], \"total_hours\": 48.0, \"revenue_per_shift\": 64941.25}', '', '2026-06-07 09:31:59.527036', 1);

--
-- Ограничения внешнего ключа сохраненных таблиц
--

--
-- Ограничения внешнего ключа таблицы `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Ограничения внешнего ключа таблицы `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Ограничения внешнего ключа таблицы `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `employees_employee`
--
ALTER TABLE `employees_employee`
  ADD CONSTRAINT `employees_employee_user_id_27bed289_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Ограничения внешнего ключа таблицы `employees_hourlyratehistory`
--
ALTER TABLE `employees_hourlyratehistory`
  ADD CONSTRAINT `employees_hourlyrate_changed_by_id_1529375f_fk_auth_user` FOREIGN KEY (`changed_by_id`) REFERENCES `auth_user` (`id`),
  ADD CONSTRAINT `employees_hourlyrate_employee_id_5627a728_fk_employees` FOREIGN KEY (`employee_id`) REFERENCES `employees_employee` (`id`);

--
-- Ограничения внешнего ключа таблицы `payroll_deduction`
--
ALTER TABLE `payroll_deduction`
  ADD CONSTRAINT `payroll_deduction_employee_id_30f29361_fk_employees_employee_id` FOREIGN KEY (`employee_id`) REFERENCES `employees_employee` (`id`);

--
-- Ограничения внешнего ключа таблицы `payroll_salarypayment`
--
ALTER TABLE `payroll_salarypayment`
  ADD CONSTRAINT `payroll_salarypaymen_employee_id_d146dcf6_fk_employees` FOREIGN KEY (`employee_id`) REFERENCES `employees_employee` (`id`);

--
-- Ограничения внешнего ключа таблицы `shifts_shift`
--
ALTER TABLE `shifts_shift`
  ADD CONSTRAINT `shifts_shift_employee_id_26a8918a_fk_employees_employee_id` FOREIGN KEY (`employee_id`) REFERENCES `employees_employee` (`id`);

--
-- Ограничения внешнего ключа таблицы `shifts_shiftreport`
--
ALTER TABLE `shifts_shiftreport`
  ADD CONSTRAINT `shifts_shiftreport_created_by_id_0634902a_fk_employees` FOREIGN KEY (`created_by_id`) REFERENCES `employees_employee` (`id`);

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
