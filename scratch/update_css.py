with open('style.css', 'a', encoding='utf-8') as f:
    f.write('''
/* ========== MANAGE DESTINATIONS ========== */
.admin-dest-controls {
    max-width: 1000px;
    margin: 0 auto 60px;
    background: rgba(255,255,255,0.92);
    border-radius: var(--card-radius, 15px);
    padding: 30px;
    box-shadow: 0 4px 24px rgba(0, 100, 120, 0.1);
}
.add-dest-form {
    margin-bottom: 40px;
    padding-bottom: 30px;
    border-bottom: 1px solid rgba(0, 198, 198, 0.2);
}
.add-dest-form h3 {
    margin-bottom: 20px;
    font-family: var(--font-display, "Playfair Display", serif);
    color: var(--primary-dark, #005a6b);
}
.add-dest-form .form-row {
    display: flex;
    gap: 16px;
    margin-bottom: 16px;
}
.add-dest-form input {
    flex: 1;
    padding: 12px;
    border-radius: 8px;
    border: 1px solid #ccc;
    font-family: var(--font-body, "Inter", sans-serif);
}
.add-dest-form input:focus {
    border-color: var(--primary, #00c6c6);
    outline: none;
}
.add-dest-form button {
    flex: 0.3;
    background: var(--primary, #00c6c6);
    color: white;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-weight: bold;
    transition: 0.3s;
}
.add-dest-form button:hover {
    background: var(--primary-dark, #005a6b);
}
.dest-table {
    box-shadow: none;
    margin: 0;
    width: 100%;
}
.action-btn {
    padding: 6px 12px;
    border: none;
    border-radius: 6px;
    cursor: pointer;
    font-weight: bold;
    font-size: 13px;
    margin: 0 4px;
    transition: 0.2s;
}
.action-btn.hide-btn {
    background: #ffc107;
    color: #333;
}
.action-btn.unhide-btn {
    background: var(--primary, #00c6c6);
    color: white;
}
.action-btn.delete-btn {
    background: var(--accent, #ff4d4d);
    color: white;
}
.action-btn:hover {
    opacity: 0.8;
}
''')
print("style.css updated")
