INSERT OR IGNORE INTO authors (author_id, name, country) VALUES
(1, 'Sabahattin Ali', 'Turkey'),
(2, 'Oguz Atay', 'Turkey'),
(3, 'George Orwell', 'United Kingdom'),
(4, 'Fyodor Dostoyevski', 'Russia'),
(5, 'Victor Hugo', 'France'),
(6, 'Yasar Kemal', 'Turkey');

INSERT OR IGNORE INTO categories (category_id, category_name) VALUES
(1, 'Novel'),
(2, 'World Classic'),
(3, 'Dystopia');

-- available_copies = total copies - active loans (return_date IS NULL)
INSERT OR IGNORE INTO books (book_id, title, author_id, category_id, available_copies) VALUES
(101, 'Kurk Mantolu Madonna', 1, 1, 4),
(102, 'Tutunamayanlar', 2, 1, 2),
(103, '1984', 3, 3, 4),
(104, 'Suc ve Ceza', 4, 2, 1),
(105, 'Sefiller', 5, 2, 6),
(106, 'Hayvan Ciftligi', 3, 3, 0),
(107, 'Ince Memed', 6, 1, 3);

INSERT OR IGNORE INTO members (member_id, full_name, email, phone) VALUES
(1, 'Idil Dogru', 'idil@mail.com', '05551112233'),
(2, 'Nazli Karabacak', 'nazli@mail.com', '05554445566'),
(3, 'Zeren Taskin', 'zeren@mail.com', '05557778899'),
(4, 'Ayse Yilmaz', 'ayse@mail.com', '05550001122'),
(5, 'Mehmet Demir', 'mehmet@mail.com', '05553334455');

INSERT OR IGNORE INTO loans (loan_id, book_id, member_id, loan_date, return_date) VALUES
(1, 101, 1, '2026-11-20', NULL),
(2, 103, 2, '2026-11-15', '2026-11-25'),
(3, 104, 3, '2026-11-28', NULL),
(4, 102, 4, '2026-11-29', NULL),
(5, 106, 4, '2026-11-30', NULL),
(6, 106, 5, '2026-12-01', NULL),
(7, 105, 5, '2026-11-10', '2026-11-18');
