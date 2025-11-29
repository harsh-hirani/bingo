const express = require('express');
const { MongoClient, ObjectId } = require('mongodb');
require('dotenv').config();

const app = express();
app.use(express.json());

// MongoDB connection
const client = new MongoClient(process.env.MONGO_URI||"mongodb://localhost:27017");
let db, usersCollection;

async function connectDB() {
  try {
    await client.connect();
    db = client.db('BingoTest'); // your DB name
    usersCollection = db.collection('ticketsTest');
    console.log('✅ Connected to MongoDB');
  } catch (err) {
    console.error('❌ DB Connection Error:', err);
    process.exit(1);
  }
}
connectDB();
app.get('/status', (req, res) => {
  res.status(200).json({'msg':"running"});
});
app.post('/upload',async (req,res)=>{
const t = req.body.ticket
const nt = t.map(e=>e.filter(k=>k))
// console.log(t);
console.log({orignal:req.body.ticket,forsearch:nt});


res.json({orignal:req.body.ticket,forsearch:nt})
})


// Start server
const PORT = process.env.PORT || 5000;
app.listen(PORT, () => console.log(`🚀 Server running on port ${PORT}`));