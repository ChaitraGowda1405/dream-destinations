import json

html_content = """<!DOCTYPE html>
<html>

<head>
    <title>Customer Dashboard</title>
    <link rel="stylesheet" href="style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <script>
        const customer =
            localStorage.getItem("customerData");

        if (!customer) {

            alert("Please Login First");

            window.location.href =
                "customer-login.html";
        }
    </script>
</head>

<body>

    <header class="dashboard-header">
        <h2>Customer Dashboard</h2>

        <div class="header-actions">
            <a href="index.html" class="back-btn">Home</a>
            <button class="nav-btn" onclick="logout()">
                Logout
            </button>
        </div>
    </header>

    <!-- DESTINATION SECTION -->
    <section>
        <h2 class="section-title" data-translate="choose_destination">
            Choose Your Destination
        </h2>

        <div class="destination-grid">

            <!-- PARIS -->
            <a href="Packages/Paris.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://www.elephantstock.com/cdn/shop/collections/eiffel-tower-paris-wall-art.jpg?v=1650446854&width=1080" class="slide active">
                        <img src="https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1499856871958-5b9627545d1a?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1431274151480-c116c68350df?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1520939817895-060bdaf4fe1b?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Paris</h3>

                        <p class="destination-tag">
                            Romantic • Luxury • Europe
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.9</span>
                            <span>5 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹1,20,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- MALDIVES -->
            <a href="Packages/Maldives.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://tse3.mm.bing.net/th/id/OIP.Fc25JoY9lQuMh185ENrjewHaE7?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3" class="slide active">
                        <img src="https://images.unsplash.com/photo-1514282401047-d79a71a590e8?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1573843981267-be1999ff37cd?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1499793983690-e29da59ef1c2?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1519046904884-53103b34b206?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Maldives</h3>

                        <p class="destination-tag">
                            Beaches • Honeymoon • Luxury
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.8</span>
                            <span>4 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹95,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- DUBAI -->
            <a href="Packages/Dubai.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://tse3.mm.bing.net/th/id/OIP.7TGrX5UdzRHQL_VZRgGQ-gHaFj?cb=defcachec2&rs=1&pid=ImgDetMain&o=7&rm=3" class="slide active">
                        <img src="https://images.unsplash.com/photo-1512453979798-5ea266f8880c?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1582672060624-9cea63137ceb?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1512632578888-169bb1346af1?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1526495124232-a04e184b168c?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Dubai</h3>

                        <p class="destination-tag">
                            Adventure • Shopping • Luxury
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.7</span>
                            <span>6 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹85,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- SWITZERLAND -->
            <a href="Packages/Switzerland.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://www.winetraveler.com/wp-content/uploads/2023/03/prettiest-swiss-mountain-villages-to-visit.jpg" class="slide active">
                        <img src="https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1495562569060-2eec283d3391?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1518098268026-4e89f1a2cb8e?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Switzerland</h3>

                        <p class="destination-tag">
                            Mountains • Snow • Scenic
                        </p>

                        <div class="mini-details">
                            <span>⭐ 5.0</span>
                            <span>7 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹1,80,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- BALI -->
            <a href="Packages/Bali.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://d22ir9aoo7cbf6.cloudfront.net/wp-content/uploads/sites/4/2019/08/Ulun-Danu-Beratan-in-Bedugul-Bali-Indonesia-.jpg" class="slide active">
                        <img src="https://images.unsplash.com/photo-1537996194471-e657df975ab4?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1554481923-a6918bd997bc?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1518548419970-58716908a8a6?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1537953773345-d172ccf13cf1?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Bali</h3>

                        <p class="destination-tag">
                            Relaxation • Nature • Couples
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.8</span>
                            <span>5 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹70,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- GOA -->
            <a href="Packages/Italy.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://images.unsplash.com/photo-1525874684015-58379d421a52?q=80&w=1200&auto=format&fit=crop" class="slide active">
                        <img src="https://images.unsplash.com/photo-1516483638261-f40889d04022?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1552832230-c0197dd311b5?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1498503182468-3b51cbb6cb24?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1471874620862-2eb282c0b798?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Italy</h3>

                        <p class="destination-tag">
                            Romance • History • Luxury
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.9</span>
                            <span>6 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹1,35,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- LONDON -->
            <a href="Packages/London.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://www.startupblink.com/blog/wp-content/uploads/2015/07/london-1024x719-1.jpg" class="slide active">
                        <img src="https://images.unsplash.com/photo-1513635269975-5969336ac1cb?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1529655683826-aba9b3e77383?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1480714378408-67cf0d13bc1b?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1520986606214-8b456906c813?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>London</h3>

                        <p class="destination-tag">
                            Heritage • Culture • City
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.8</span>
                            <span>6 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹1,40,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- TOKYO -->
            <a href="Packages/Tokyo.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://static.toiimg.com/photo/57961644/.jpg" class="slide active">
                        <img src="https://images.unsplash.com/photo-1503899036084-c55cdd92da26?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1536098561742-ca998e48cbcc?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1554797589-7241f4bce4f9?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Tokyo</h3>

                        <p class="destination-tag">
                            Technology • Food • Culture
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.9</span>
                            <span>5 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹1,10,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

            <!-- SINGAPORE -->
            <a href="Packages/Singapore.html" class="destination-link">
                <div class="card">
                    <div class="slideshow">
                        <img src="https://t3.ftcdn.net/jpg/00/77/16/10/240_F_77161061_FdevXEertWnL3j7yeYCpH3xfD823cibi.jpg" class="slide active">
                        <img src="https://images.unsplash.com/photo-1525625293386-3f8f99389edd?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1506377247377-2a5b3b417ebb?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1565967511849-76a60a516170?q=80&w=1200&auto=format&fit=crop" class="slide">
                        <img src="https://images.unsplash.com/photo-1546436836-07a91091f160?q=80&w=1200&auto=format&fit=crop" class="slide">
                    </div>

                    <div class="card-content">
                        <h3>Singapore</h3>

                        <p class="destination-tag">
                            Modern • Family • Attractions
                        </p>

                        <div class="mini-details">
                            <span>⭐ 4.7</span>
                            <span>4 Days</span>
                        </div>

                        <p class="destination-price">
                            Starting from ₹90,000
                        </p>

                        <button class="explore-btn">
                            Explore Package →
                        </button>
                    </div>
                </div>
            </a>

        </div>
    </section>

    <!-- PACKAGE SECTION -->
    <section>
        <h2 class="section-title">Select Tour Package</h2>

        <div class="package-container">

            <div class="package-card">
                <h3>Silver Package</h3>
                <p>3 Days / 2 Nights</p>
                <p class="price">₹25,000</p>
            </div>

            <div class="package-card highlight">
                <h3>Gold Package</h3>
                <p>5 Days / 4 Nights</p>
                <p class="price">₹45,000</p>
            </div>

            <div class="package-card">
                <h3>Platinum Package</h3>
                <p>7 Days / 6 Nights</p>
                <p class="price">₹70,000</p>
            </div>

        </div>
    </section>

    <!-- BOOKING FORM -->
    <section id="booking-section">

        <h2 class="section-title">Book your Tickets</h2>

        <div class="booking-container">

            <!-- LEFT PANEL -->

            <div class="booking-left">

                <h2>
                    Book Your <br>
                    Dream Trip
                </h2>

                <p>
                    Fast, secure & hassle-free reservations.
                    Our travel experts handle the rest.
                </p>

                <ul>
                    <li>✔ Instant confirmation</li>
                    <li>✔ Free cancellation within 24 hours</li>
                    <li>✔ Premium accommodation & support</li>
                    <li>✔ Secure international travel assistance</li>
                </ul>

            </div>

            <!-- RIGHT FORM -->

            <div class="booking-right">

                <form class="booking-form">

                    <!-- NAME + EMAIL -->

                    <div class="form-row">

                        <div class="input-group">
                            <label>FULL NAME</label>

                            <input type="text" name="name" placeholder="Enter your full name" required>
                        </div>

                        <div class="input-group">

                            <label>EMAIL</label>

                            <input type="email" name="email" placeholder="Enter your email" required>
                        </div>

                    </div>

                    <!-- DESTINATION -->

                    <div class="input-group">

                        <label>DESTINATION</label>

                        <select name="destination" id="destinationSelect" required>

                            <option value="">Select destination</option>

                            <option>Paris</option>
                            <option>Maldives</option>
                            <option>Dubai</option>
                            <option>Switzerland</option>
                            <option>Bali</option>
                            <option>Italy</option>
                            <option>London</option>
                            <option>Tokyo</option>
                            <option>Singapore</option>

                        </select>

                    </div>

                    <!-- DATES -->

                    <div class="form-row">

                        <div class="input-group">

                            <label>DEPARTURE DATE</label>

                            <input type="date" id="departureDate" required>

                        </div>

                        <div class="input-group">

                            <label>RETURN DATE</label>

                            <input type="date" id="returnDate" readonly>

                        </div>

                    </div>

                    <!-- TRIP DAYS -->

                    <div class="input-group">

                        <label>TRIP DURATION</label>

                        <input type="text" id="tripDays" readonly>

                    </div>

                    <!-- PACKAGE + TRAVELLERS -->

                    <div class="form-row">

                        <!-- PACKAGE -->

                        <div class="input-group">

                            <label>PACKAGE</label>

                            <select name="package" id="packageSelect" required>

                                <option>Solo Traveller</option>
                                <option>Couple Package</option>
                                <option>Family Package</option>
                                <option>Group Package</option>

                            </select>

                        </div>

                        <!-- TRAVELLERS -->

                        <div class="input-group">

                            <label>TRAVELLERS</label>

                            <div class="traveller-box">

                                <input type="number" id="travellerCount" name="travellers" min="1" value="1" required>

                                <span id="travellerLabel">
                                    Traveller
                                </span>

                            </div>

                        </div>

                    </div>

                    <!-- SUBMIT -->

                    <button type="submit" class="book-btn">
                        Confirm Booking →
                    </button>

                </form>

            </div>

        </div>

    </section>

    <!-- TESTIMONIAL SECTION -->
    <section>
        <h2 class="section-title">What Our Clients Say</h2>

        <div class="testimonial-container">

            <div class="testimonial-card">
                <p>"Best travel experience ever! Everything was perfectly managed."</p>
                <h4>- Ananya</h4>
            </div>

            <div class="testimonial-card">
                <p>"Affordable packages with luxury comfort. Highly recommended!"</p>
                <h4>- Rahul</h4>
            </div>

            <div class="testimonial-card">
                <p>"Smooth booking process and amazing destinations."</p>
                <h4>- Megha</h4>
            </div>

        </div>
    </section>

    <script>

        /* =========================================
           URL AUTO PACKAGE ROUTING
        ========================================= */
        const customerToken =
            localStorage.getItem("customerToken");

        if (!customerToken) {

            alert("Please Login First");

            window.location.href =
                "customer-login.html";
        }

        const params = new URLSearchParams(window.location.search);

        const selectedDestination = params.get("destination");
        const selectedPackage = params.get("package");

        if (selectedDestination) {
            document.getElementById("destinationSelect").value = selectedDestination;
        }

        if (selectedPackage) {
            document.getElementById("packageSelect").value = selectedPackage;
        }

        /* =========================================
           DESTINATION DAYS SYSTEM
        ========================================= */

        const destinationDays = {
            "Paris": 5,
            "Maldives": 4,
            "Dubai": 6,
            "Switzerland": 7,
            "Bali": 5,
            "Italy": 6,
            "London": 6,
            "Tokyo": 5,
            "Singapore": 4
        };

        const departureDate = document.getElementById("departureDate");
        const returnDate = document.getElementById("returnDate");
        const tripDays = document.getElementById("tripDays");
        const destinationSelect = document.getElementById("destinationSelect");

        function updateTripDates() {

            const destination = destinationSelect.value;
            const days = destinationDays[destination];

            if (!departureDate.value || !days) {

                returnDate.value = "";
                tripDays.value = "";
                return;
            }

            const startDate = new Date(departureDate.value);
            const endDate = new Date(startDate);

            endDate.setDate(startDate.getDate() + (days - 1));

            returnDate.value = endDate.toISOString().split("T")[0];

            tripDays.value =
                days + " Days / " + (days - 1) + " Nights";
        }

        departureDate.addEventListener("change", updateTripDates);
        destinationSelect.addEventListener("change", updateTripDates);

        /* =========================================
           PACKAGE → TRAVELLER SYSTEM
        ========================================= */

        const packageSelect = document.getElementById("packageSelect");
        const travellerCount = document.getElementById("travellerCount");
        const travellerLabel = document.getElementById("travellerLabel");

        function updateTravellerSystem() {

            const selected = packageSelect.value;

            if (selected === "Solo Traveller") {

                travellerCount.value = 1;
                travellerCount.min = 1;
                travellerCount.readOnly = true;
                travellerLabel.innerText = "Traveller";
            }

            else if (selected === "Couple Package") {

                travellerCount.value = 2;
                travellerCount.min = 2;
                travellerCount.readOnly = false;
                travellerLabel.innerText = "Couples";
            }

            else if (selected === "Family Package") {

                travellerCount.value = 4;
                travellerCount.min = 4;
                travellerCount.readOnly = false;
                travellerLabel.innerText = "Family Members";
            }

            else if (selected === "Group Package") {

                travellerCount.value = 5;
                travellerCount.min = 5;
                travellerCount.readOnly = false;
                travellerLabel.innerText = "Guests";
            }
        }

        packageSelect.addEventListener("change", updateTravellerSystem);

        updateTravellerSystem();

        /* =========================================
           PACKAGE PRICE SYSTEM
        ========================================= */

        const packagePrices = {

            "Solo Traveller": 120000,
            "Couple Package": 210000,
            "Family Package": 380000,
            "Group Package": 750000
        };

        /* =========================================
           BOOKING FORM → PAYMENT PAGE
        ========================================= */

        const bookingForm = document.querySelector(".booking-form");

        bookingForm.addEventListener("submit", function (e) {

            e.preventDefault();

            const bookingData = {

                name:
                    document.querySelector("[name='name']").value,

                email:
                    document.querySelector("[name='email']").value,

                destination:
                    destinationSelect.value,

                departureDate:
                    departureDate.value,

                returnDate:
                    returnDate.value,

                tripDays:
                    tripDays.value,

                package:
                    packageSelect.value,

                travellers:
                    travellerCount.value,

                amount:
                    packagePrices[packageSelect.value]
            };

            if (
                bookingData.name === "" ||
                bookingData.email === "" ||
                bookingData.destination === "" ||
                bookingData.departureDate === ""
            ) {

                alert("Please fill all booking details.");
                return;
            }

            localStorage.setItem(
                "bookingData",
                JSON.stringify(bookingData)
            );

            alert("Booking Details Saved Successfully ✅");

            window.location.href = "payment.html";
        });

        /* =========================================
           AI CHATBOT
        ========================================= */

        function toggleAssistant() {

            document
                .getElementById("aiPanel")
                .classList
                .toggle("show-ai");
        }

        function quickAsk(text) {

            document
                .getElementById("userInput")
                .value = text;

            sendMessage();
        }

        function sendMessage() {

            const input = document.getElementById("userInput");

            const message = input.value.trim().toLowerCase();

            if (message === "") return;

            const chatBody = document.getElementById("chatBody");

            chatBody.innerHTML += `
        <div class="user-message">
            ${message}
        </div>
    `;

            let reply = "";

            if (message.includes("honeymoon") || message.includes("couple")) {

                reply = `
        • Maldives <br>
        • Paris <br>
        • Bali
        `;
            }

            else if (message.includes("family")) {

                reply = `
        • Switzerland <br>
        • Singapore <br>
        • London
        `;
            }

            else if (message.includes("budget") || message.includes("cheap")) {

                reply = `
        • Bali <br>
        • Singapore <br>
        • Dubai
        `;
            }

            else {

                reply = `
        • Paris <br>
        • Bali <br>
        • Switzerland
        `;
            }

            setTimeout(() => {

                chatBody.innerHTML += `
            <div class="bot-message">
                ${reply}
            </div>
        `;

                chatBody.scrollTop = chatBody.scrollHeight;

            }, 500);

            input.value = "";
        }

        function customerLogout() {

            localStorage.removeItem("customerToken");

            localStorage.removeItem("customerData");

            window.location.href =
                "customer-login.html";
        }

        /* =========================================
           SLIDESHOW SYSTEM
        ========================================= */
        document.querySelectorAll('.slideshow').forEach(slideshow => {
            let slides = slideshow.querySelectorAll('.slide');
            if (slides.length <= 1) return;
            let current = 0;
            setInterval(() => {
                slides[current].classList.remove('active');
                current = (current + 1) % slides.length;
                slides[current].classList.add('active');
            }, 3000); // 3 seconds per slide
        });

    </script>

</body>

</html>
"""

with open("customer.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("done")
