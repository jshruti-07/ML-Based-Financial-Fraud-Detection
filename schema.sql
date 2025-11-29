CREATE TABLE IF NOT EXISTS users (
  user_id SERIAL PRIMARY KEY,
  age INT,
  gender VARCHAR(10),
  city VARCHAR(100),
  account_created DATE
);

CREATE TABLE IF NOT EXISTS devices (
  device_id SERIAL PRIMARY KEY,
  user_id INT REFERENCES users(user_id),
  ip_address VARCHAR(50),
  device_type VARCHAR(50),
  device_location VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS merchants (
  merchant_id SERIAL PRIMARY KEY,
  merchant_name VARCHAR(200),
  merchant_city VARCHAR(100),
  category VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS transactions (
  trans_id BIGSERIAL PRIMARY KEY,
  user_id INT,
  merchant_id INT,
  device_id INT,
  amount NUMERIC(12,2),
  trans_time TIMESTAMP,
  trans_type VARCHAR(50),
  is_fraud SMALLINT,
  raw_features JSONB
);

CREATE INDEX IF NOT EXISTS idx_trans_time ON transactions(trans_time);
CREATE INDEX IF NOT EXISTS idx_user_time ON transactions(user_id, trans_time);
