INSERT INTO users (username, email, password_hash)
VALUES ('admin', 'admin@m39.local', 'use-flask-seed-demo-command-to-generate-hash')
ON CONFLICT DO NOTHING;

INSERT INTO bts (name, latitude, longitude, radius, frequency, transmission_power, status)
VALUES
('Tashkent M39-01', 41.2995, 69.2401, 18, 1800, 46, 'active'),
('Sirdarya M39-02', 40.7971, 68.6617, 22, 2100, 47, 'active'),
('Jizzakh M39-03', 40.1250, 67.8800, 20, 1800, 45, 'active'),
('Samarkand M39-04', 39.6542, 66.9597, 24, 2600, 48, 'active')
ON CONFLICT DO NOTHING;

