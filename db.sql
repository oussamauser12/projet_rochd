-- Désactivation temporaire des contraintes FK
SET FOREIGN_KEY_CHECKS = 0;

-- Suppression et création de la base
DROP DATABASE IF EXISTS projetgest;
CREATE DATABASE projetgest;-- Désactivation des contraintes pour éviter les erreurs de blocage
SET FOREIGN_KEY_CHECKS = 0;

-- Suppression de la base
DROP DATABASE IF EXISTS projetgest;

-- Création à neuf
CREATE DATABASE projetgest;

SET FOREIGN_KEY_CHECKS = 1;
USE projetgest;
DELETE FROM PERSONNEL_MEDICAL WHERE matricule = 'MED001';
SET FOREIGN_KEY_CHECKS = 1;

----------------------------------------------------
-- TABLE : ELEVE
----------------------------------------------------
CREATE TABLE ELEVE (
    id_eleve INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    classe VARCHAR(20),
    sexe ENUM('M','F') NOT NULL,
    grp_sanguin ENUM('A+','A-','B+','B-','AB+','AB-','O+','O-'),
    telephone_parent VARCHAR(15)
);

----------------------------------------------------
-- TABLE : DOSSIER_MEDICAL
----------------------------------------------------
CREATE TABLE DOSSIER_MEDICAL (
    id_dossier INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT UNIQUE NOT NULL,
    antecedents TEXT,
    allergies VARCHAR(200),
    note_medicale INT,
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    CHECK (note_medicale BETWEEN 1 AND 10)
);

----------------------------------------------------
-- TABLE : PERSONNEL_MEDICAL
----------------------------------------------------
CREATE TABLE PERSONNEL_MEDICAL (
    id_personnel INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    fonction ENUM('Infirmier','Medecin','Aide-Soignant') NOT NULL,
    matricule VARCHAR(50) UNIQUE NOT NULL,
    telephone VARCHAR(20) NOT NULL
);

----------------------------------------------------
-- TABLE : CONSULTATION
----------------------------------------------------
CREATE TABLE CONSULTATION (
    id_consultation INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT ,
    id_personnel INT NOT NULL,
    date_consultation DATE NOT NULL,
    type_consultation ENUM('Consultation','Urgence','Controle') NOT NULL,
    symptomes TEXT,
    diagnostic TEXT,
    decisions ENUM('Repos','Traitement','Transfert'),
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
);

----------------------------------------------------
-- TABLE : PRESCRIPTION
----------------------------------------------------
CREATE TABLE PRESCRIPTION (
    id_prescription INT AUTO_INCREMENT PRIMARY KEY,
    id_consultation INT UNIQUE NOT NULL,
    instructions TEXT,
    FOREIGN KEY (id_consultation) REFERENCES CONSULTATION(id_consultation)
);

----------------------------------------------------
-- TABLE : MEDICAMENT
----------------------------------------------------
CREATE TABLE MEDICAMENT (
    id_medicament INT AUTO_INCREMENT PRIMARY KEY,
    nom_medicament VARCHAR(100) NOT NULL,
    effets_secondaires TEXT
);

----------------------------------------------------
-- TABLE : PRESCRIPTION_MEDICAMENT
----------------------------------------------------
CREATE TABLE PRESCRIPTION_MEDICAMENT (
    id_prescription INT,
    id_medicament INT,
    dose VARCHAR(50),
    frequence VARCHAR(50),
    duree VARCHAR(50),
    PRIMARY KEY (id_prescription, id_medicament),
    FOREIGN KEY (id_prescription) REFERENCES PRESCRIPTION(id_prescription),
    FOREIGN KEY (id_medicament) REFERENCES MEDICAMENT(id_medicament)
);

----------------------------------------------------
-- TABLE : RENDEZ_VOUS
----------------------------------------------------
CREATE TABLE RENDEZ_VOUS (
    id_rdv INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT,
    id_personnel INT,
    date_rdv DATE NOT NULL,
    type_rdv ENUM('Consultation','Urgence','Controle') NOT NULL,
    statut ENUM('Planifie','Confirme','Annule','Termine') NOT NULL,
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
);

----------------------------------------------------
-- TABLE : VACCINATION
----------------------------------------------------
CREATE TABLE VACCINATION (
    id_vaccination INT  PRIMARY KEY,
    id_eleve INT,
    id_personnel INT,
    nom_vaccin VARCHAR(50) NOT NULL,
    date_vaccin DATE NOT NULL,
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve),
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
);

----------------------------------------------------
-- INSERTION DES DONNÉES
----------------------------------------------------
INSERT INTO MEDICAMENT (nom_medicament, effets_secondaires) 
VALUES ('Paracétamol 500mg', 'Rares, consulter notice');

INSERT INTO MEDICAMENT (nom_medicament, effets_secondaires) 
VALUES ('Ibuprofène 200mg', 'Irritation estomac possible');

INSERT INTO MEDICAMENT (nom_medicament, effets_secondaires) 
VALUES ('Antiseptique local', 'Aucun connu');

INSERT INTO MEDICAMENT (nom_medicament, effets_secondaires) 
VALUES ('Sérum physiologique', 'Utilisation externe');
-- ELEVE
INSERT INTO ELEVE (nom, prenom, date_naissance, classe, sexe, grp_sanguin, telephone_parent) VALUES
('El Amrani', 'Youssef', '2010-03-14', '6A', 'M', 'A+', '0612345678'),
('Bennani', 'Salma', '2011-07-22', '5A', 'F', 'O+', '0654879321'),
('El Fassi', 'Othmane', '2009-05-10', '6B', 'M', 'B+', '0678452130'),
('Rahmani', 'Aya', '2012-01-05', '4A', 'F', 'AB+', '0669874512'),
('Bouchaib', 'Hamza', '2008-12-19', '7A', 'M', 'O-', '0698745120'),
('Lamrani', 'Sara', '2010-08-30', '6A', 'F', 'A-', '0674125893'),
('Kadiri', 'Yassine', '2009-11-22', '6C', 'M', 'AB-', '0611458796'),
('Jaidi', 'Meriem', '2011-02-14', '5B', 'F', 'B+', '0625897412'),
('Ghazali', 'Ayoub', '2010-09-01', '6B', 'M', 'A+', '0678945123'),
('Tahiri', 'Imane', '2012-04-11', '4B', 'F', 'O+', '0662314578');

-- DOSSIER_MEDICAL
INSERT INTO DOSSIER_MEDICAL (id_eleve, antecedents, allergies, note_medicale) VALUES
(1,'Asthme', 'Aucune', 7),
(2,'Aucun', 'Pollen', 8),
(3,'Sinusite', 'Arachide', 6),
(4,'Migraine', 'Lactose', 9),
(5,'Anémie', 'Oeufs', 5),
(6,'Aucun', 'Aucune', 8),
(7,'Diabète type 1', 'Aucune', 4),
(8,'Aucun', 'Aucune', 7),
(9,'Problèmes cardiaques légers', 'Aucune', 6),
(10,'Aucun', 'Aucune', 9);

-- PERSONNEL_MEDICAL
INSERT INTO PERSONNEL_MEDICAL (nom, prenom, fonction, matricule, telephone) VALUES
('El Fassi','Mouna','Infirmier','INF001','0611111111'),
('Karimi','Hassan','Medecin','MED001','0622222222'),
('Bouhssine','Samira','Infirmier','INF002','0633333333'),
('Yahyaoui','Omar','Medecin','MED002','0644444444'),
('Lamrani','Nawal','Assistant','ASS001','0655555555');

-- CONSULTATION
INSERT INTO CONSULTATION (id_eleve,id_personnel,date_consultation,type_consultation,symptomes,diagnostic,decisions) VALUES
(1,1,'2025-01-12','Consultation','Toux légère','Rhume','Repos'),
(2,2,'2025-01-14','Urgence','Fièvre 39','Infection virale','Traitement'),
(3,3,'2025-01-15','Consultation','Maux de tête','Migraine','Repos'),
(4,1,'2025-01-16','Controle','Contrôle général','RAS','Repos'),
(5,4,'2025-01-17','Urgence','Évanouissement','Anémie sévère','Transfert'),
(6,2,'2025-01-18','Consultation','Douleurs ventre','Gastro','Traitement'),
(7,3,'2025-01-19','Controle','Suivi diabète','Glycémie élevée','Traitement'),
(8,1,'2025-01-20','Consultation','Toux sèche','Allergie','Traitement'),
(9,4,'2025-01-21','Urgence','Douleur thoracique','Suspicion cardiaque','Transfert'),
(10,1,'2025-01-22','Consultation','Fièvre légère','Infection','Traitement');

-- PRESCRIPTION
INSERT INTO PRESCRIPTION (id_consultation,instructions) VALUES
(1,'Boire beaucoup d’eau'),
(2,'Repos + antipyrétique'),
(3,'Éviter les écrans'),
(6,'Hydratation + régime'),
(7,'Suivi glycémie quotidien'),
(8,'Éviter poussière'),
(10,'Repos et vitamines');

-- MEDICAMENT
INSERT INTO MEDICAMENT (nom_medicament, effets_secondaires) VALUES
('Paracétamol', 'Antidouleur et antipyrétique'),
('Ibuprofène', 'Anti-inflammatoire'),
('Amoxicilline', 'Antibiotique large spectre'),
('Cétirizine', 'Antihistaminique'),
('Salbutamol', 'Bronchodilatateur'),
('Azithromycine', 'Antibiotique'),
('Sirop de Toux', 'Traitement de la toux');

-- PRESCRIPTION_MEDICAMENT
--- ATTENTION : Les IDs ci-dessous sont ceux générés par l'auto-incrémentation
--- dans la table PRESCRIPTION (1, 2, 3, 4, 5, 6, 7)
INSERT INTO PRESCRIPTION_MEDICAMENT VALUES
(1, 1, '500mg', '2 fois/jour', '3 jours'),  -- Prescription ID 1 (Consultation 1)
(2, 2, '400mg', '2 fois/jour', '5 jours'),  -- Prescription ID 2 (Consultation 2)
(3, 3, '1g', '1 fois/jour', '5 jours'),     -- Prescription ID 3 (Consultation 3)
(4, 4, '10ml', '3 fois/jour', '4 jours'),   -- Prescription ID 4 (Consultation 6)
(5, 5, '2 inhalations', '3 fois/jour', '2 jours'), -- Prescription ID 5 (Consultation 7)
(6, 6, '1 sachet', '1 fois/jour', '5 jours'), -- Prescription ID 6 (Consultation 8)
(7, 7, '5ml', '2 fois/jour', '4 jours');    -- Prescription ID 7 (Consultation 10)

-- RENDEZ-VOUS
INSERT INTO RENDEZ_VOUS (id_eleve,id_personnel,date_rdv,type_rdv,statut) VALUES
(1,1,'2025-02-01','Consultation','Planifie'),
(2,2,'2025-02-02','Urgence','Confirme'),
(3,3,'2025-02-03','Controle','Planifie'),
(4,1,'2025-02-04','Consultation','Annule'),
(5,4,'2025-02-06','Controle','Planifie');

-- VACCINATION
INSERT INTO VACCINATION (id_eleve,id_personnel,nom_vaccin,date_vaccin,rappel_necessaire) VALUES
(1,1,'BCG','2025-01-10','NON'),
(2,2,'Grippe','2025-01-12','OUI'),
(3,3,'Tétanos','2025-01-13','NON'),
(4,1,'Grippe','2025-01-14','OUI'),
(5,4,'Hépatite B','2025-01-15','NON');
-- 1. Nettoyage de l'ancienne base
SET FOREIGN_KEY_CHECKS = 0;
DROP DATABASE IF EXISTS projetgest;
CREATE DATABASE projetgest CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE projetgest;

-- 2. Table PERSONNEL_MEDICAL (Nécessaire pour LoginManager)
CREATE TABLE PERSONNEL_MEDICAL (
    id_personnel INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    fonction ENUM('Médecin', 'Infirmier', 'Aide-Soignant') DEFAULT 'Infirmier',
    login VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
) ENGINE=InnoDB;

-- 3. Table ELEVE (Utilisée par QuerySelectField)
CREATE TABLE ELEVE (
    id_eleve INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    classe VARCHAR(50) NOT NULL,
    date_naissance DATE,
    genre ENUM('M', 'F'),
    contact_parent VARCHAR(100)
) ENGINE=InnoDB;

-- 4. Table CONSULTATION (Correction des ENUM pour LookupError)
CREATE TABLE CONSULTATION (
    id_consultation INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT NOT NULL,
    id_personnel INT NOT NULL,
    date_consultation DATE NOT NULL,
    type_consultation ENUM('Consultation', 'Urgence', 'Controle') NOT NULL,
    symptomes TEXT,
    diagnostic TEXT,
    decisions ENUM('Repos', 'Traitement', 'Transfert') DEFAULT 'Repos',
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve) ON DELETE CASCADE,
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
) ENGINE=InnoDB;

-- 5. Table VACCINATION (Cohérence avec routes.py)
CREATE TABLE VACCINATION (
    id_vaccin INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT NOT NULL,
    id_personnel INT NOT NULL,
    nom_vaccin VARCHAR(100) NOT NULL,
    date_vaccin DATE NOT NULL,
    rappel_necessaire ENUM('OUI', 'NON') DEFAULT 'NON',
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve) ON DELETE CASCADE,
    FOREIGN KEY (id_personnel) REFERENCES PERSONNEL_MEDICAL(id_personnel)
) ENGINE=InnoDB;

-- 6. Table RENDEZ_VOUS (Module Agenda)
CREATE TABLE RENDEZ_VOUS (
    id_rdv INT AUTO_INCREMENT PRIMARY KEY,
    id_eleve INT NOT NULL,
    date_heure DATETIME NOT NULL,
    motif VARCHAR(255),
    statut ENUM('Prévu', 'Confirmé', 'Annulé') DEFAULT 'Prévu',
    FOREIGN KEY (id_eleve) REFERENCES ELEVE(id_eleve) ON DELETE CASCADE
) ENGINE=InnoDB;

SET FOREIGN_KEY_CHECKS = 1;
USE projetgest;

ALTER TABLE PERSONNEL_MEDICAL 
ADD COLUMN matricule VARCHAR(50) AFTER fonction,
ADD COLUMN telephone VARCHAR(20) AFTER matricule;