USE se_diagnostico;

INSERT INTO enfermedad (nombre, descripcion) VALUES
('Resfriado común', 'Infección viral leve de vías respiratorias superiores, autolimitada.'),
('Influenza estacional', 'Infección respiratoria aguda por virus de influenza, con fiebre y malestar intenso.'),
('Neumonía adquirida en la comunidad', 'Infección del parénquima pulmonar adquirida fuera del hospital.'),
('Gastroenteritis aguda infecciosa', 'Inflamación aguda del tracto gastrointestinal de origen infeccioso.'),
('Diabetes mellitus tipo 2 descompensada', 'Alteración crónica del metabolismo de la glucosa con control deficiente.'),
('Hipertensión arterial sistémica no controlada', 'Elevación crónica de la presión arterial sin control adecuado.'),
('COVID-19 leve-moderado', 'Infección por SARS-CoV-2 con afectación respiratoria leve a moderada.');

INSERT INTO sintoma (nombre) VALUES
('Rinorrea'),
('Congestión nasal'),
('Dolor de garganta'),
('Tos seca'),
('Tos productiva'),
('Cefalea'),
('Mialgias'),
('Malestar general'),
('Fatiga'),
('Disnea'),
('Dolor torácico al respirar'),
('Náusea'),
('Vómito'),
('Diarrea'),
('Dolor abdominal tipo cólico'),
('Poliuria'),
('Polidipsia'),
('Pérdida de peso no intencionada'),
('Visión borrosa'),
('Palpitaciones'),
('Mareo');

INSERT INTO signo (nombre) VALUES
('Fiebre > 38 °C'),
('Febrícula 37.5–38 °C'),
('Taquicardia'),
('Taquipnea'),
('Saturación de O2 baja (< 94 %)'),
('Presión arterial elevada'),
('Deshidratación clínica'),
('Dolor a la palpación abdominal'),
('Estertores crepitantes'),
('Hiperemia faríngea'),
('Exudado faríngeo'),
('Índice de masa corporal elevado');

-- Resfriado común
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'Resfriado común'
  AND s.nombre IN ('Rinorrea','Congestión nasal','Dolor de garganta','Tos seca','Cefalea','Malestar general');

-- Influenza estacional
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'Influenza estacional'
  AND s.nombre IN ('Cefalea','Mialgias','Malestar general','Tos seca','Fatiga');

-- Neumonía adquirida en la comunidad
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'Neumonía adquirida en la comunidad'
  AND s.nombre IN ('Tos productiva','Disnea','Dolor torácico al respirar','Cefalea','Malestar general');

-- Gastroenteritis aguda infecciosa
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'Gastroenteritis aguda infecciosa'
  AND s.nombre IN ('Dolor abdominal tipo cólico','Náusea','Vómito','Diarrea','Malestar general','Fatiga');

-- Diabetes mellitus tipo 2 descompensada
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'Diabetes mellitus tipo 2 descompensada'
  AND s.nombre IN ('Poliuria','Polidipsia','Pérdida de peso no intencionada','Visión borrosa','Fatiga');

-- Hipertensión arterial sistémica no controlada
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'Hipertensión arterial sistémica no controlada'
  AND s.nombre IN ('Cefalea','Mareo','Palpitaciones','Visión borrosa','Fatiga');

-- COVID-19 leve-moderado
INSERT INTO enfermedad_sintoma (id_enfermedad, id_sintoma)
SELECT e.id_enfermedad, s.id_sintoma
FROM enfermedad e, sintoma s
WHERE e.nombre = 'COVID-19 leve-moderado'
  AND s.nombre IN ('Tos seca','Disnea','Cefalea','Mialgias','Malestar general','Fatiga','Dolor de garganta');

-- Resfriado común
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'Resfriado común'
  AND g.nombre IN ('Febrícula 37.5–38 °C','Hiperemia faríngea');

-- Influenza estacional
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'Influenza estacional'
  AND g.nombre IN ('Fiebre > 38 °C','Taquicardia','Hiperemia faríngea');

-- Neumonía adquirida en la comunidad
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'Neumonía adquirida en la comunidad'
  AND g.nombre IN ('Fiebre > 38 °C','Taquipnea','Estertores crepitantes','Saturación de O2 baja (< 94 %)');

-- Gastroenteritis aguda infecciosa
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'Gastroenteritis aguda infecciosa'
  AND g.nombre IN ('Febrícula 37.5–38 °C','Deshidratación clínica','Dolor a la palpación abdominal');

-- Diabetes mellitus tipo 2 descompensada
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'Diabetes mellitus tipo 2 descompensada'
  AND g.nombre IN ('Deshidratación clínica','Índice de masa corporal elevado');

-- Hipertensión arterial sistémica no controlada
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'Hipertensión arterial sistémica no controlada'
  AND g.nombre IN ('Presión arterial elevada','Taquicardia','Índice de masa corporal elevado');

-- COVID-19 leve-moderado
INSERT INTO enfermedad_signo (id_enfermedad, id_signo)
SELECT e.id_enfermedad, g.id_signo
FROM enfermedad e, signo g
WHERE e.nombre = 'COVID-19 leve-moderado'
  AND g.nombre IN ('Fiebre > 38 °C','Febrícula 37.5–38 °C','Taquipnea','Saturación de O2 baja (< 94 %)');
