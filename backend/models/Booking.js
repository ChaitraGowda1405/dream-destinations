const mongoose = require("mongoose");

const bookingSchema = new mongoose.Schema({

    name: String,

    email: String,

    destination: String,

    package: String,

    travellers: Number,

    amount: Number,

    paymentMethod: String

},
{
    timestamps: true
});

module.exports =
mongoose.model("Booking", bookingSchema);