CREATE TABLE books (
    id INTEGER PRIMARY KEY
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    description TEXT,
    cover_image_url TEXT
);

INSERT INTO books ('id', 'title', 'author', 'cover_image_url')
VALUES ('1', 'Famous', 'Berry','GnomonImages/2Famous.jpg');