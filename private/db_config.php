<?php
// Spike: deployed with the site into web/private/ (blocked by .htaccess).
// The password placeholder below is replaced by the deploy workflow with the DB_PASSWORD GitHub Actions secret.
// Never put the real password in this file.
return [
    'host'     => 'localhost',      // usually localhost on shared hosting; the control panel shows the DB host
    'name'     => 'wumulo1mysql',      // database name from the control panel
    'user'     => 'wumulo1dbuser',  // database user from the control panel
    'password' => '__DB_PASSWORD_REPLACED_BY_DEPLOY__',
];
