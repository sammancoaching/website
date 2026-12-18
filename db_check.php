<?php
// Spike: does PHP run on our host, and can it write to and read from the MySQL database?
// Upload to the `web` folder by FTP, open https://sammancoaching.org/db_check.php, then DELETE it.
// It reads the database login from db_config.php one folder ABOVE `web`, so the password is never served.

header('Content-Type: text/plain; charset=utf-8');

echo "PHP runs: version " . PHP_VERSION . "\n";
echo "PDO MySQL driver: " . (in_array('mysql', PDO::getAvailableDrivers()) ? 'yes' : 'NO') . "\n";

// Preferred: one folder above web. Fallback if the host won't let us write there:
// web/private/db_config.php, with a .htaccess in web/private that denies all access.
$config_file = null;
foreach ([dirname(__DIR__) . '/db_config.php', __DIR__ . '/private/db_config.php'] as $candidate) {
    if (file_exists($candidate)) { $config_file = $candidate; break; }
}
if ($config_file === null) {
    echo "No db_config.php found above web or in web/private. Upload it and reload.\n";
    exit;
}
echo "Config found in: " . ($config_file === __DIR__ . '/private/db_config.php' ? 'web/private' : 'above web') . "\n";
$config = require $config_file;

try {
    $db = new PDO(
        "mysql:host={$config['host']};dbname={$config['name']};charset=utf8mb4",
        $config['user'],
        $config['password'],
        [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]
    );
    echo "Connected to database: yes\n";

    $db->exec("CREATE TABLE IF NOT EXISTS spike_check (
        id INT AUTO_INCREMENT PRIMARY KEY,
        written_at DATETIME NOT NULL
    )");
    $db->exec("INSERT INTO spike_check (written_at) VALUES (NOW())");
    echo "Wrote a row: yes\n";

    $rows = $db->query("SELECT id, written_at FROM spike_check ORDER BY id DESC LIMIT 5")->fetchAll(PDO::FETCH_ASSOC);
    echo "Read back the latest rows:\n";
    foreach ($rows as $row) {
        echo "  #{$row['id']} at {$row['written_at']}\n";
    }
    echo "\nSpike passed. Now delete db_check.php from the server.\n";
} catch (PDOException $e) {
    // Show only the error code, so no connection details leak.
    echo "Database error, code " . $e->getCode() . ". Check host, name and user in db_config.php.\n";
}
