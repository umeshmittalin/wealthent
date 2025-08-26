-- Minimal seed roles
INSERT INTO roles (id,name) VALUES 
(1,'Advisor') ON CONFLICT DO NOTHING,
(2,'Compliance') ON CONFLICT DO NOTHING,
(3,'Supervisor') ON CONFLICT DO NOTHING,
(4,'Ops') ON CONFLICT DO NOTHING,
(5,'Client') ON CONFLICT DO NOTHING;
