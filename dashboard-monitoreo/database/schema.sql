-- Tabla: servers
CREATE TABLE servers (
    id          INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    ip_address  VARCHAR(45)  NOT NULL,          -- soporta IPv6
    environment ENUM('development', 'staging', 'production') NOT NULL DEFAULT 'production',
    is_active   TINYINT(1)   NOT NULL DEFAULT 1,
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Tabla: logs
CREATE TABLE logs (
    id          BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,  -- BIGINT porque van a crecer mucho
    server_id   INT UNSIGNED NOT NULL,
    level       ENUM('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL') NOT NULL,
    message     VARCHAR(1000) NOT NULL,
    source      VARCHAR(255) NULL,              -- archivo o módulo que generó el log
    metadata    JSON NULL,                      -- datos extra sin estructura fija
    created_at  TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),  -- precisión en milisegundos

    CONSTRAINT fk_logs_server FOREIGN KEY (server_id) REFERENCES servers(id) ON DELETE CASCADE,

    INDEX idx_level      (level),
    INDEX idx_server     (server_id),
    INDEX idx_created_at (created_at),
    INDEX idx_server_level_time (server_id, level, created_at)  -- índice compuesto para consultas frecuentes
);

-- Tabla: alerts
CREATE TABLE alerts (
    id           INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    log_id       BIGINT UNSIGNED NOT NULL,
    status       ENUM('pending', 'sent', 'failed', 'resolved') NOT NULL DEFAULT 'pending',
    channel      ENUM('email', 'webhook', 'slack') NOT NULL,
    message_sent TEXT NULL,
    triggered_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    resolved_at  TIMESTAMP NULL DEFAULT NULL,

    CONSTRAINT fk_alerts_log FOREIGN KEY (log_id) REFERENCES logs(id) ON DELETE CASCADE,

    INDEX idx_status      (status),
    INDEX idx_triggered   (triggered_at)
);

-- Datos de prueba
INSERT INTO servers (name, ip_address, environment) VALUES
    ('web-server-01', '192.168.1.10', 'production'),
    ('api-server-01', '192.168.1.11', 'production'),
    ('dev-local',     '127.0.0.1',    'development');