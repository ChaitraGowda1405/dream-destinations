import re

with open('admin.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Table Headers
headers_old = """
        <th>Email</th>

        <th>Destination</th>

        <th>Package</th>

        <th>Travellers</th>

        <th>Payment Method</th>

        <th>Payment Status</th>

        <th>Amount</th>

        <th>Booking Date</th>

        <th>Action</th>
"""
headers_new = """
        <th>Email</th>
        <th>Destination</th>
        <th>Package</th>
        <th>Travellers</th>
        <th>Trip Dates</th>
        <th>Amount</th>
        <th>Booking Date</th>
        <th>Status</th>
        <th>Action</th>
"""
content = content.replace(headers_old, headers_new)

# 2. Update Table Row template
row_old = """
    <td>${b.name}</td>
    <td>${b.email}</td>
    <td>${b.destination}</td>
    <td>${b.package}</td>
    <td>${b.travellers}</td>
    <td>${b.paymentMethod || "N/A"}</td>
    <td>${b.paymentStatus}</td>
    <td>${b.amount}</td>

    <td>
        ${b.createdAt
        ? new Date(b.createdAt).toLocaleString()
        : "No Date"}
    </td>

                    <td>

                        <button
                        onclick="deleteBooking('${b._id}')"
"""

row_new = """
    <td>${b.name}</td>
    <td>${b.email}</td>
    <td>${b.destination}</td>
    <td>${b.package}</td>
    <td>${b.travellers}</td>
    <td>${b.departureDate} - ${b.returnDate}</td>
    <td>${b.amount}</td>
    <td>
        ${b.createdAt ? new Date(b.createdAt).toLocaleString() : "No Date"}
    </td>
    <td>
        <span style="color: ${b.bookingStatus === 'Accepted' ? 'green' : (b.bookingStatus === 'Rejected' ? 'red' : 'orange')}; font-weight: bold;">
            ${b.bookingStatus || 'Pending'}
        </span>
    </td>
    <td>
        ${(!b.bookingStatus || b.bookingStatus === 'Pending') ? 
        `<button onclick="updateBookingStatus('${b._id}', 'Accepted')" class="action-btn unhide-btn">Accept</button>
         <button onclick="updateBookingStatus('${b._id}', 'Rejected')" class="action-btn hide-btn">Reject</button>` 
        : ''}
        <button onclick="deleteBooking('${b._id}')" class="action-btn delete-btn">Delete</button>
"""
content = content.replace(row_old, row_new)

# 3. Add updateBookingStatus JS function
js_new = """
/* =========================
   UPDATE BOOKING STATUS
========================= */
async function updateBookingStatus(id, status) {
    if(!confirm(`Are you sure you want to ${status} this booking?`)) return;
    try {
        await fetch(`http://localhost:5000/api/book/${id}/status`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json",
                "Authorization": adminToken
            },
            body: JSON.stringify({ bookingStatus: status })
        });
        loadBookings();
    } catch(err) {
        console.log(err);
    }
}
"""

if "updateBookingStatus" not in content:
    content = content.replace("async function deleteBooking(id){", js_new + "\nasync function deleteBooking(id){")

with open('admin.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("admin.html updated successfully!")
