const express = require("express");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
const router = express.Router();

const User = require("../models/User");

const SECRET_KEY = "travel_secret_key";

/* =========================
   REGISTER CUSTOMER
========================= */

router.post("/register", async (req, res) => {

    try {

        const { name, email, password } = req.body;

        const existingUser = await User.findOne({ email });

        if(existingUser){

            return res.json({
                success: false,
                message: "Email already exists"
            });
        }

        const hashedPassword =
        await bcrypt.hash(password, 10);

        const user = new User({
            name,
            email,
            password: hashedPassword,
            role: "customer"
        });

        await user.save();

        res.json({
            success: true,
            message: "Registration Successful"
        });

    }

    catch(error){

        console.log(error);

        res.json({
            success: false,
            message: "Server Error"
        });
    }

});

/* =========================
   LOGIN
========================= */

router.post("/login", async (req, res) => {

    try {

        const { email, password, role } = req.body;

        const user = await User.findOne({ email });

        if(!user){

            return res.json({
                success: false,
                message: "User Not Found"
            });
        }

        const isMatch =
        await bcrypt.compare(password, user.password);

        if(!isMatch){

            return res.json({
                success: false,
                message: "Invalid Password"
            });
        }

        if(user.role !== role){

            return res.json({
                success: false,
                message: "Unauthorized Access"
            });
        }

        const token = jwt.sign(
            {
                id: user._id,
                role: user.role
            },
            SECRET_KEY,
            {
                expiresIn: "1d"
            }
        );

        res.json({
            success: true,
            token,
            user
        });

    }

    catch(error){

        console.log(error);

        res.json({
            success: false,
            message: "Server Error"
        });

    }

});

module.exports = router;
