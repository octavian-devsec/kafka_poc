-- Creation of metrics table
CREATE TABLE IF NOT EXISTS metrics (
  metric_id SERIAL NOT NULL,
  url VARCHAR(512) NOT NULL,
  elapsed NUMERIC(8, 5) NOT NULL,
  code INT NOT NULL,
  PRIMARY KEY (metric_id)
);