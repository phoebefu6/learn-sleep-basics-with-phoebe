/* sb-node.js - runs the real browser engine (assets/sb-live.js) under node and prints its canon. */
var SB = require("../assets/sb-live.js");
process.stdout.write(JSON.stringify(SB.canon()));
