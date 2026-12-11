<?php
// Basics4AI visitor counter.
// Stores one whole number. No IP addresses, names or cookies are kept.
//   POST            -> adds 1 (called once per browser by assets/visitor-count.js)
//   GET ?key=SECRET -> shows the number (SECRET is the text in counter-data/secret.txt)
$dir  = __DIR__ . '/counter-data';
$file = $dir . '/count.txt';
header('Cache-Control: no-store');

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    header('Content-Type: application/json');
    $ua = isset($_SERVER['HTTP_USER_AGENT']) ? $_SERVER['HTTP_USER_AGENT'] : '';
    // Skip search-engine crawlers, monitors and scripts.
    if ($ua === '' || preg_match('/bot|crawl|spider|slurp|monitor|preview|headless|lighthouse|curl|wget|python|uptime|pingdom/i', $ua)) {
        echo '{"ok":true,"counted":false}';
        exit;
    }
    $fp = @fopen($file, 'c+');
    if (!$fp) {
        http_response_code(500);
        echo '{"ok":false}';
        exit;
    }
    flock($fp, LOCK_EX);
    $n = (int) trim((string) stream_get_contents($fp));
    $n++;
    ftruncate($fp, 0);
    rewind($fp);
    fwrite($fp, (string) $n);
    fflush($fp);
    flock($fp, LOCK_UN);
    fclose($fp);
    echo '{"ok":true,"counted":true}';
    exit;
}

// Private view: only with the secret key.
$secretFile = $dir . '/secret.txt';
$secret = is_file($secretFile) ? trim((string) file_get_contents($secretFile)) : '';
$key = isset($_GET['key']) ? (string) $_GET['key'] : '';
if ($secret === '' || !hash_equals($secret, $key)) {
    http_response_code(404);
    exit;
}
header('Content-Type: text/plain; charset=utf-8');
echo is_file($file) ? (int) trim((string) file_get_contents($file)) : 0;
