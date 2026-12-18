<?php
// Spike: deployed with the site into web/private/ (blocked by .htaccess). Emily pastes the real password ON THE SERVER only.
// Remove this file from the repo after the first deploy, so later deploys don't overwrite the server copy.
return [
    'host'     => 'localhost',      // usually localhost on shared hosting; the control panel shows the DB host
    'name'     => 'wumulo1mysql',      // database name from the control panel
    'user'     => 'wumulo1dbuser',  // database user from the control panel
    'password' => 'PASTE FROM YOUR PASSWORD MANAGER',
];
