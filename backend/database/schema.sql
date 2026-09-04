USE smart_campus_lost_found;

CREATE TABLE users (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('user', 'admin') NOT NULL DEFAULT 'user',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    INDEX idx_users_role (role),
    INDEX idx_users_active (is_active)
);

CREATE TABLE items (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    item_code VARCHAR(6) NOT NULL UNIQUE,
    type ENUM('LOST', 'FOUND') NOT NULL,
    item_name VARCHAR(150) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    color VARCHAR(100),
    brand VARCHAR(100),
    model VARCHAR(100),
    serial_number VARCHAR(150),
    location VARCHAR(255) NOT NULL,
    latitude DECIMAL(10,7),
    longitude DECIMAL(10,7),
    identifying_details TEXT,
    reported_by BIGINT UNSIGNED NOT NULL,
    status ENUM('LOST', 'FOUND', 'CLAIMED', 'RESOLVED') NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_items_reported_by
        FOREIGN KEY (reported_by)
        REFERENCES users(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT chk_items_latitude
        CHECK (latitude IS NULL OR latitude BETWEEN -90 AND 90),

    CONSTRAINT chk_items_longitude
        CHECK (longitude IS NULL OR longitude BETWEEN -180 AND 180),

    INDEX idx_items_type_status (type, status),
    INDEX idx_items_category (category),
    INDEX idx_items_reported_by (reported_by),
    INDEX idx_items_location (location),
    INDEX idx_items_created_at (created_at),
    INDEX idx_items_serial_number (serial_number)
);

CREATE TABLE item_images (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    item_id BIGINT UNSIGNED NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    original_filename VARCHAR(255) NOT NULL,
    mime_type VARCHAR(100) NOT NULL,
    file_size BIGINT UNSIGNED NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_item_images_item
        FOREIGN KEY (item_id)
        REFERENCES items(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    INDEX idx_item_images_item_id (item_id)
);

CREATE TABLE matches (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    match_code VARCHAR(20) NOT NULL UNIQUE,
    lost_item_id BIGINT UNSIGNED NOT NULL,
    found_item_id BIGINT UNSIGNED NOT NULL,
    score DECIMAL(5,2) NOT NULL,
    match_level ENUM(
        'STRONG_MATCH',
        'HIGH_POSSIBLE_MATCH',
        'POSSIBLE_MATCH',
        'WEAK_MATCH'
    ) NOT NULL,
    status ENUM(
        'SUGGESTED',
        'CONFIRMED',
        'REJECTED'
    ) NOT NULL DEFAULT 'SUGGESTED',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    confirmed_at DATETIME NULL,

    CONSTRAINT fk_matches_lost_item
        FOREIGN KEY (lost_item_id)
        REFERENCES items(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT fk_matches_found_item
        FOREIGN KEY (found_item_id)
        REFERENCES items(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT chk_matches_score
        CHECK (score BETWEEN 0 AND 100),

    CONSTRAINT uq_matches_item_pair
        UNIQUE (lost_item_id, found_item_id),

    INDEX idx_matches_lost_item (lost_item_id),
    INDEX idx_matches_found_item (found_item_id),
    INDEX idx_matches_status (status),
    INDEX idx_matches_score (score)
);

CREATE TABLE claims (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    claim_code VARCHAR(20) NOT NULL UNIQUE,
    item_id BIGINT UNSIGNED NOT NULL,
    claimant_id BIGINT UNSIGNED NOT NULL,
    claim_description TEXT NOT NULL,
    status ENUM(
        'PENDING',
        'APPROVED',
        'REJECTED',
        'CANCELLED'
    ) NOT NULL DEFAULT 'PENDING',
    reviewed_by BIGINT UNSIGNED NULL,
    reviewed_at DATETIME NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_claims_item
        FOREIGN KEY (item_id)
        REFERENCES items(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT fk_claims_claimant
        FOREIGN KEY (claimant_id)
        REFERENCES users(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT fk_claims_reviewer
        FOREIGN KEY (reviewed_by)
        REFERENCES users(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    INDEX idx_claims_item_id (item_id),
    INDEX idx_claims_claimant_id (claimant_id),
    INDEX idx_claims_status (status),
    INDEX idx_claims_reviewed_by (reviewed_by)
);

CREATE TABLE audit_logs (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT UNSIGNED NULL,
    action VARCHAR(100) NOT NULL,
    entity_type VARCHAR(50) NOT NULL,
    entity_id BIGINT UNSIGNED NULL,
    details JSON NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_audit_logs_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,

    INDEX idx_audit_logs_user_id (user_id),
    INDEX idx_audit_logs_entity (entity_type, entity_id),
    INDEX idx_audit_logs_action (action),
    INDEX idx_audit_logs_created_at (created_at)
);
