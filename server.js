const express = require('express');
const app = express();
app.get('/', (req, res) => res.writeHead(200, { 'Content-Type': 'text/plain' }).end('Hello, World!\n'));
app.get('/good-evening', (req, res) => res.writeHead(200, { 'Content-Type': 'text/plain' }).end('Good evening\n'));
app.listen(3000);
