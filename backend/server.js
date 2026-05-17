const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");

const app = express();

/* =========================
   MIDDLEWARE
========================= */

app.use(cors());
app.use(express.json());

/* =========================
   MONGODB CONNECTION
========================= */

mongoose.connect(
  "mongodb://127.0.0.1:27017/travelDB",
  {
    useNewUrlParser: true,
    useUnifiedTopology: true,
  }
)
.then(() => {
  console.log("✅ MongoDB Connected");
})
.catch((err) => {
  console.log(err);
});

/* =========================
   USER SCHEMA
========================= */

const userSchema = new mongoose.Schema(
{
  name: String,

  email: {
    type: String,
    unique: true
  },

  mobile: String,

  password: String,

  role: {
    type: String,
    enum: ["admin", "customer"],
    default: "customer"
  }
},
{
  timestamps: true
}
);

const User = mongoose.model("User", userSchema);

/* =========================
   BOOKING SCHEMA
========================= */

const bookingSchema = new mongoose.Schema({

  name: String,

  email: String,

  destination: String,

  departureDate: String,

  returnDate: String,

  tripDays: String,

  package: String,

  travellers: Number,

  amount: Number,

  paymentMethod: String,

  paymentStatus: String,

  paymentDate: {

    type: Date,

    default: Date.now
  },

  bookingStatus: {
    type: String,
    default: "Pending"
  }

},
{
  timestamps: true
});

const Booking = mongoose.model(
  "Booking",
  bookingSchema
);

/* =========================
   JWT SECRET
========================= */

const JWT_SECRET = "travelwebsite_secret_key";

/* =========================
   REGISTER CUSTOMER
========================= */

app.post("/api/register", async (req, res) => {

  try {

    const { name, email, mobile, password, role = "customer" } = req.body;

    const existingUser = await User.findOne({ email });

    if (existingUser) {

      return res.json({
        success: false,
        message: "User already exists"
      });

    }

    const hashedPassword =
      await bcrypt.hash(password, 10);

    const user = new User({

      name,
      email,
      mobile,
      password: hashedPassword,
      role

    });

    await user.save();

    res.json({

      success: true,
      message: "Registration Successful"

    });

  }

  catch (error) {

    console.log(error);

    res.status(500).json({

      success: false,
      message: "Server Error"

    });

  }

});

/* =========================
   ADMIN REGISTER
========================= */

app.post("/api/admin/register", async (req, res) => {

  try {

    const { name, email, password } = req.body;

    const existingAdmin =
      await User.findOne({ email });

    if (existingAdmin) {

      return res.json({

        success: false,
        message: "Admin already exists"

      });

    }

    const hashedPassword =
      await bcrypt.hash(password, 10);

    const admin = new User({

      name,
      email,
      password: hashedPassword,
      role: "admin"

    });

    await admin.save();

    res.json({

      success: true,
      message: "Admin Registered Successfully"

    });

  }

  catch (error) {

    console.log(error);

    res.status(500).json({

      success: false

    });

  }

});

/* =========================
   LOGIN
========================= */

app.post("/api/login", async (req, res) => {

  try {

    const { email, password, role = "customer" } = req.body;

    const user = await User.findOne({ email });

    if (!user) {

      return res.json({

        success: false,
        message: "User Not Found"

      });

    }

    if (user.role !== role) {

      return res.json({

        success: false,
        message: "Unauthorized Access"

      });

    }

    const isMatch =
      await bcrypt.compare(
        password,
        user.password
      );

    if (!isMatch) {

      return res.json({

        success: false,
        message: "Invalid Password"

      });

    }

    const token = jwt.sign(

      {
        id: user._id,
        role: user.role
      },

      JWT_SECRET,

      {
        expiresIn: "7d"
      }

    );

    res.json({

      success: true,
      token,
      user: {
        id: user._id,
        name: user.name,
        email: user.email,
        mobile: user.mobile,
        role: user.role
      }

    });

  }

  catch (error) {

    console.log(error);

    res.status(500).json({

      success: false

    });

  }

});

/* =========================
   AUTH MIDDLEWARE
========================= */

const verifyToken = (req, res, next) => {

  const token =
    req.headers.authorization;

  if (!token) {

    return res.status(401).json({

      success: false,
      message: "Access Denied"

    });

  }

  try {

    const verified =
      jwt.verify(token, JWT_SECRET);

    req.user = verified;

    next();

  }

  catch (error) {

    res.status(400).json({

      success: false,
      message: "Invalid Token"

    });

  }

};

/* =========================
   SAVE BOOKING
========================= */

app.post(
"/api/book",
verifyToken,

async (req,res) => {

    try{

        const booking =
        new Booking(req.body);

        await booking.save();

        res.json({

            success:true,

            message:
            "Booking Saved Successfully"

        });

    }

    catch(error){

        console.log(error);

        res.status(500).json({

            success:false,

            message:
            "Server Error"

        });

    }

});

/* =========================
   GET BOOKINGS
========================= */

app.get(
"/api/bookings",
verifyToken,

async (req,res) => {

    try{

        const bookings =
        await Booking.find()
        .sort({createdAt:-1});

        res.json(bookings);

    }

    catch(error){

        console.log(error);

        res.status(500).json({

            success:false

        });

    }

});

/* =========================
   DELETE BOOKING
========================= */

app.delete(
"/api/book/:id",
verifyToken,

async (req,res) => {

    try{

        await Booking.findByIdAndDelete(
        req.params.id
        );

        res.json({

            success:true

        });

    }

    catch(error){

        console.log(error);

        res.status(500).json({

            success:false

        });

    }

});

/* =========================
   UPDATE BOOKING STATUS
========================= */

app.put(
"/api/book/:id/status",
verifyToken,
async (req,res) => {
    try{
        const { bookingStatus } = req.body;
        await Booking.findByIdAndUpdate(
            req.params.id,
            { bookingStatus }
        );
        res.json({ success:true });
    }
    catch(error){
        console.log(error);
        res.status(500).json({ success:false });
    }
});

/* =========================
   SERVER
========================= */

const PORT = 5000;

app.listen(PORT, () => {

    console.log(
    `✅ Server Running on Port ${PORT}`
    );

});

