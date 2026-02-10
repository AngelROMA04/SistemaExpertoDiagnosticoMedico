-- Base de datos para Sistema Experto de Diagnóstico Médico
-- Charset: utf8mb4 para soportar acentos/emoji
CREATE DATABASE IF NOT EXISTS se_diagnostico
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;
USE se_diagnostico;

-- Tabla de Pacientes
CREATE TABLE IF NOT EXISTS paciente (
  id_paciente INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  edad TINYINT UNSIGNED NOT NULL,
  genero ENUM('Masculino','Femenino','Otro') NOT NULL,
  creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- Tabla de Médicos
CREATE TABLE IF NOT EXISTS medico (
  id_medico INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  especialidad VARCHAR(120) NOT NULL,
  cedula VARCHAR(32) NOT NULL,
  UNIQUE KEY uk_medico_cedula (cedula),
  creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- Tabla de Enfermedades
CREATE TABLE IF NOT EXISTS enfermedad (
  id_enfermedad INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(160) NOT NULL,
  descripcion TEXT
) ENGINE=InnoDB;

-- Tabla de Síntomas
CREATE TABLE IF NOT EXISTS sintoma (
  id_sintoma INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(160) NOT NULL
) ENGINE=InnoDB;

-- Tabla de Signos
CREATE TABLE IF NOT EXISTS signo (
  id_signo INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(160) NOT NULL
) ENGINE=InnoDB;

-- Relación Enfermedad-Síntoma (N:M)
CREATE TABLE IF NOT EXISTS enfermedad_sintoma (
  id_enfermedad INT NOT NULL,
  id_sintoma INT NOT NULL,
  PRIMARY KEY (id_enfermedad, id_sintoma),
  CONSTRAINT fk_es_enf   FOREIGN KEY (id_enfermedad) REFERENCES enfermedad(id_enfermedad) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_es_sint  FOREIGN KEY (id_sintoma) REFERENCES sintoma(id_sintoma)       ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

-- Relación Enfermedad-Signo (N:M)
CREATE TABLE IF NOT EXISTS enfermedad_signo (
  id_enfermedad INT NOT NULL,
  id_signo INT NOT NULL,
  PRIMARY KEY (id_enfermedad, id_signo),
  CONSTRAINT fk_esi_enf  FOREIGN KEY (id_enfermedad) REFERENCES enfermedad(id_enfermedad) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_esi_sig  FOREIGN KEY (id_signo)      REFERENCES signo(id_signo)           ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB;

-- Tabla de Diagnósticos
CREATE TABLE IF NOT EXISTS diagnostico (
  id_diagnostico INT AUTO_INCREMENT PRIMARY KEY,
  id_paciente INT NOT NULL,
  id_medico INT NOT NULL,
  id_enfermedad INT NOT NULL,
  fecha_diagnostico DATE NOT NULL,
  observaciones TEXT,
  creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_diag_pac FOREIGN KEY (id_paciente)   REFERENCES paciente(id_paciente)     ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_diag_med FOREIGN KEY (id_medico)     REFERENCES medico(id_medico)         ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT fk_diag_enf FOREIGN KEY (id_enfermedad) REFERENCES enfermedad(id_enfermedad) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB;
