const express = require('express');
const app = express();
/** Answers GET / with the plain-text body "Hello, World!". */
app.get('/', (req, res) => res.writeHead(200, { 'Content-Type': 'text/plain' }).end('Hello, World!\n'));
/** Answers GET /good-evening with the plain-text body "Good evening". */
app.get('/good-evening', (req, res) => res.writeHead(200, { 'Content-Type': 'text/plain' }).end('Good evening\n'));
app.listen(3000);
