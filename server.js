const express = require('express');
const sqlite3 = require('sqlite3').verbose();
const fs = require('fs');
const path = require('path');
const { exec, spawn } = require('child_process');
const multer = require('multer');

// Initialize the Express application
const app = express();
app.use(express.json()); // Middleware to parse JSON



const PORT = 3000;
app.listen(PORT, () => {
  return console.log(`Server running on port ${PORT}`);
});


let playingSounds = {};

// Connect to the SQLite database
const db = new sqlite3.Database('./myDweetDB.db', (err) => {
  if (err) {
    return console.error(err.message);
  }
  console.log('Connected to the SQlite database.');
});

// Create a table (if not already existing)
db.run(`CREATE TABLE IF NOT EXISTS dweets (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  thing TEXT,
  content TEXT,
  timestamp DATETIME DEFAULT (STRFTIME('%Y-%m-%d %H:%M:%f', 'NOW'))
)`);

// Endpoint to store multiple dweets at once
app.post('/dweet/multiple/for/:thing', (req, res) => {
  const { thing } = req.params;
  const contents = req.body; // Assuming contents is an array of objects

  const placeholders = contents.map(() => '(?, ?)').join(', ');
  const sql = `INSERT INTO dweets (thing, content) VALUES ${placeholders}`;

  const params = [];
  contents.forEach(content => {
    params.push(thing);
    params.push(JSON.stringify(content)); // Convert each content object to a string
  });
  db.run(sql, params, function(err) {
    if (err) {
      return console.error(err.message);
    }
    res.send({ message: `Dweet stored for ${thing}`, id: this.lastID, response: "" });
  });
});

// Endpoint to store a dweet
app.post('/dweet/for/:thing', (req, res) => {
  const { thing } = req.params;
  const content = JSON.stringify(req.body); // Convert JSON content to a string to store in DB
  db.run(`INSERT INTO dweets (thing, content) VALUES (?, ?)`, [thing, content], function(err) {
    if (err) {
      return console.error(err.message);
    }
    res.send({ message: `Dweets stored for ${thing}`, id: this.lastID, response: "" });
  });
});

// Endpoint to retrieve dweets for a thing
app.get('/get/dweets/for/:thing', (req, res) => {
  const { thing } = req.params;
  db.all(`SELECT * FROM dweets WHERE thing = ? ORDER BY id DESC`, [thing], (err, rows) => {
    if (err) {
      return console.error(err.message);
    }
    res.json({ thing: thing, response: {dweets: rows} });
  });
});

// Endpoint to retrieve latest dweet for a thing
app.get('/get/latest/dweet/for/:thing', (req, res) => {
  const { thing } = req.params;
  db.all(`SELECT * FROM dweets WHERE thing = ? ORDER BY id DESC LIMIT 1`, [thing], (err, rows) => {
    if (err) {
      return console.error(err.message);
    }
    res.json({ thing: thing, response: {dweets: rows} });
  });
});


// Endpoint to delete an entire thing
app.delete('/delete/dweets/for/:thing', (req, res) => {
  const { thing } = req.params;
  db.all(`DELETE FROM dweets WHERE thing = ?`, [thing], (err, rows) => {
    if (err) {
      return console.error(err.message);
    }
    res.json({ thing: thing, response: {dweets: rows} });
  });
});


const storage = multer.diskStorage({
    destination: function (req, file, cb) {
        const dirPath = path.dirname(file.originalname);
        fs.mkdir(dirPath, { recursive: true }, (err) => {
            if (err) {
                return cb(err, dirPath);
            }
            cb(null, dirPath);
        });
    },
    filename: function (req, file, cb) {
        cb(null, path.basename(file.originalname));
    }
});

const upload = multer({ storage: storage });
// Endpoint to upload a file
app.post('/data/upload', (req, res) => {
    // Retrieve the parameter "filename" from "req"
    const { filename, file_content } = req.body;

    // Validate input
    if (!filename || !file_content) {
        return res.status(400).json({ response: "Filename or file content missing" });
    }

    // Determine the directory path
    const dirPath = path.dirname(filename);

    // Ensure the directory exists
    fs.mkdir(dirPath, { recursive: true }, (err) => {
        if (err) {
            console.error("Error creating directory:", err);
            return res.status(500).json({ response: "Error creating directory" });
        }

        // Create a file "filename" with content "file_content"
        fs.writeFile(filename, file_content, (err) => {
            if (err) {
                console.error("Error writing file:", err);
                return res.status(500).json({ response: "Error writing file" });
            }

            // Send a JSON as response : {response: "OK"}
            res.json({ response: "OK" });
        });
    });
});



app.post('/data/upload-file', upload.single('file'), (req, res) => {
    if (!req.file) {
        return res.status(400).json({ response: "No file uploaded." });
    }

    // File is automatically saved to the destination folder with the filename
    // Send a JSON response indicating success
    res.json({ response: "OK", filePath: req.file.path });
});

// Endpoint to display text using Python script
app.post('/display-text', (req, res) => {
    const {text } = req.body;

    // Validate input
    if (typeof text !== 'string') {
        return res.status(400).json({ response: "Invalid input. RGB values must be between 0 and 255 and text must be a string." });
    }

    // Construct the command to run the Python script
    const command = `python3 write_text.py "${text}"`;

    // Execute the Python script
    exec(command, (error, stdout, stderr) => {
        if (error) {
            console.error("Error executing Python script:", error);
            return res.status(500).json({ response: "Error executing Python script" });
        }
        if (stderr) {
            console.error("Python script stderr:", stderr);
            return res.status(500).json({ response: stderr });
        }

        // Send back whatever the Python script outputs
        res.json({ response: stdout });
    });
});

// Function to execute a shell command
function sendSignal(pid, signal, callback) {
    exec(`kill -s ${signal} ${pid}`, (error, stdout, stderr) => {
        if (error) {
            console.error(`Error sending signal to process ${pid}:`, error);
            return callback(`Error sending signal: ${error.message}`);
        }
        if (stderr) {
            console.error(`stderr from kill command for process ${pid}:`, stderr);
            return callback(`Command error: ${stderr}`);
        }
        console.log(`Sent signal ${signal} to process ${pid}:`, stdout);
        //callback(null, `Sent signal ${signal} to PID ${pid}`);
    });
}

app.post('/play-sound', (req, res) => {
    const { sound_path } = req.body;

    // Validate input
    if (!fs.existsSync(sound_path)) {
        return res.status(400).json({ response: `Invalid input. File ${sound_path} not found.` });
    }

    // Construct the command to run the Python script
    const command = `python3 play_sound.py "${sound_path}"`;

    // Execute the Python script
    const child = spawn("python3", ["play_sound.py", sound_path]);

    // Store process reference
    playingSounds[child.pid] = child;

    // Send back the PID to the client
    res.json({ pid: child.pid });
});

app.post('/stop-sound', (req, res) => {
    const { pid } = req.body;
    const process = playingSounds[pid];
    if (process) {
        process.kill('SIGTERM');
        delete playingSounds[pid];
        res.json({ response: `Stopped playing sound with PID ${pid}` });
    } else {
        res.status(404).json({ response: "Process not found" });
    }
});




// Close the database connection when the server is closing
process.on('SIGINT', () => {
  db.close((err) => {
    if (err) {
      return console.error(err.message);
    }
    console.log('Database connection closed.');
    process.exit(0);
  });
});

