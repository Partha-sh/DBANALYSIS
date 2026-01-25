-- Drop the table if it already exists (safety reset)
DROP TABLE IF EXISTS feedback;

-- Create feedback table
CREATE TABLE feedback (
    id SERIAL PRIMARY KEY,
    message TEXT NOT NULL,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
