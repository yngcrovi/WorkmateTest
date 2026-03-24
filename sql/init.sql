CREATE TABLE IF NOT EXISTS student (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    fio TEXT NOT NULL UNIQUE, 

    CONSTRAINT unique_fio UNIQUE (fio)
);

CREATE TABLE IF NOT EXISTS coffee_spent (
    id SERIAL PRIMARY KEY,
    student_id uuid NOT NULL,
    price FLOAT NOT NULL,
    dt date NOT NULL,

    CONSTRAINT fk_student
    FOREIGN KEY (student_id)
    REFERENCES student(id)
    ON DELETE CASCADE
);