import os
import uuid
import streamlit as st
import database as db

db.init_db()

st.set_page_config(
    page_title="CampusSurplus | Student Book Exchange",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Session state initialization
for key, default in [
    ("role", None),
    ("current_user", None),
    ("selected_book", None),
    ("order_confirmed", False),
    ("seller_phone_lookup", ""),
]:
    if key not in st.session_state:
        st.session_state[key] = default

# Continuous Auto-Shifting Color Themes, Animated Backgrounds & Motion CSS
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: #0F172A;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    /* Continuous 4-Palette Background Color Cycle (24s loop) */
    @keyframes canvasColorCycle {
        0%, 100% {
            background-color: #EEF2FF;
            background-image:
                radial-gradient(at 10% 10%, rgba(99, 102, 241, 0.24) 0px, transparent 52%),
                radial-gradient(at 88% 18%, rgba(168, 85, 247, 0.20) 0px, transparent 50%),
                radial-gradient(at 50% 92%, rgba(56, 189, 248, 0.18) 0px, transparent 55%);
        }
        33% {
            background-color: #ECFDF5;
            background-image:
                radial-gradient(at 15% 15%, rgba(16, 185, 129, 0.24) 0px, transparent 52%),
                radial-gradient(at 85% 22%, rgba(20, 184, 166, 0.22) 0px, transparent 50%),
                radial-gradient(at 45% 90%, rgba(59, 130, 246, 0.16) 0px, transparent 55%);
        }
        66% {
            background-color: #FFF1F2;
            background-image:
                radial-gradient(at 12% 14%, rgba(244, 63, 94, 0.20) 0px, transparent 52%),
                radial-gradient(at 86% 20%, rgba(249, 115, 22, 0.20) 0px, transparent 50%),
                radial-gradient(at 50% 90%, rgba(245, 158, 11, 0.18) 0px, transparent 55%);
        }
    }

    /* Synced Hero Banner & Primary Button Color Cycle */
    @keyframes heroColorCycle {
        0%, 100% {
            background-position: 0% 50%;
            box-shadow: 0 22px 42px -12px rgba(79, 70, 229, 0.38);
        }
        33% {
            background-position: 50% 50%;
            box-shadow: 0 22px 42px -12px rgba(13, 148, 136, 0.36);
        }
        66% {
            background-position: 100% 50%;
            box-shadow: 0 22px 42px -12px rgba(225, 29, 72, 0.35);
        }
    }

    /* Ambient Orb Color & Drift Cycle */
    @keyframes orbDriftOne {
        0%, 100% {
            transform: translate(0px, 0px) scale(1);
            background: rgba(99, 102, 241, 0.26);
        }
        33% {
            transform: translate(45px, -25px) scale(1.1);
            background: rgba(16, 185, 129, 0.25);
        }
        66% {
            transform: translate(-20px, 35px) scale(0.95);
            background: rgba(244, 63, 94, 0.22);
        }
    }

    @keyframes orbDriftTwo {
        0%, 100% {
            transform: translate(0px, 0px) scale(1);
            background: rgba(168, 85, 247, 0.22);
        }
        33% {
            transform: translate(-40px, 30px) scale(1.08);
            background: rgba(14, 165, 233, 0.22);
        }
        66% {
            transform: translate(30px, -30px) scale(0.96);
            background: rgba(249, 115, 22, 0.22);
        }
    }

    @keyframes fadeSlideUp {
        0% { opacity: 0; transform: translateY(18px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    @keyframes shimmerSweep {
        0% { transform: translateX(-120%) rotate(25deg); }
        100% { transform: translateX(280%) rotate(25deg); }
    }

    @keyframes borderPulse {
        0%, 100% { border-left-color: #4F46E5; }
        33% { border-left-color: #0D9488; }
        66% { border-left-color: #E11D48; }
    }

    .stApp {
        animation: canvasColorCycle 24s ease-in-out infinite;
        overflow-x: hidden;
    }

    /* Floating Ambient Light Orbs */
    .ambient-orb-1, .ambient-orb-2 {
        position: fixed;
        border-radius: 50%;
        filter: blur(80px);
        z-index: 0;
        pointer-events: none;
    }
    .ambient-orb-1 {
        width: 420px;
        height: 420px;
        top: -90px;
        left: -70px;
        animation: orbDriftOne 24s ease-in-out infinite;
    }
    .ambient-orb-2 {
        width: 460px;
        height: 460px;
        bottom: -110px;
        right: -90px;
        animation: orbDriftTwo 24s ease-in-out infinite;
    }

    /* Multi-Palette Animated Hero Banner */
    .hero-box {
        background: linear-gradient(120deg, #1E1B4B, #4F46E5, #064E3B, #0D9488, #881337, #E11D48);
        background-size: 320% 320%;
        animation: heroColorCycle 24s ease-in-out infinite, fadeSlideUp 0.6s ease-out;
        padding: 2.6rem 2.8rem;
        border-radius: 22px;
        color: #FFFFFF;
        margin-bottom: 1.8rem;
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    .hero-box::after {
        content: "";
        position: absolute;
        top: -50%;
        left: 0;
        width: 35%;
        height: 200%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.16), transparent);
        animation: shimmerSweep 5.5s infinite;
        pointer-events: none;
    }
    .hero-pill {
        display: inline-block;
        background: rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.35);
        color: #FEF08A;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 0.32rem 0.9rem;
        border-radius: 999px;
        margin-bottom: 0.85rem;
    }
    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        margin: 0 0 0.45rem 0;
        letter-spacing: -0.03em;
        color: #FFFFFF;
    }
    .hero-sub {
        font-size: 1.06rem;
        color: rgba(255, 255, 255, 0.9);
        margin: 0;
        max-width: 680px;
        line-height: 1.55;
    }

    /* Glassmorphic Elevated Cards */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255, 255, 255, 0.84) !important;
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 18px !important;
        border: 1px solid rgba(255, 255, 255, 0.9) !important;
        box-shadow: 0 10px 28px -6px rgba(15, 23, 42, 0.08);
        animation: fadeSlideUp 0.55s ease-out both;
        transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1),
                    box-shadow 0.28s ease,
                    background 0.28s ease;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-6px) scale(1.01);
        background: rgba(255, 255, 255, 0.96) !important;
        box-shadow: 0 22px 38px -10px rgba(79, 70, 229, 0.2);
    }

    /* Metric Cards with Color-Cycling Accent Border */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.86);
        backdrop-filter: blur(14px);
        padding: 1.15rem 1.4rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.95);
        border-left: 5px solid #4F46E5;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
        animation: fadeSlideUp 0.5s ease-out both, borderPulse 24s ease-in-out infinite;
        transition: transform 0.25s ease;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-3px);
    }
    [data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-weight: 800;
    }

    /* Subject & Price Badges */
    .badge {
        display: inline-block;
        background: linear-gradient(135deg, #EEF2FF 0%, #E0E7FF 100%);
        color: #4338CA;
        border: 1px solid #C7D2FE;
        padding: 0.24rem 0.75rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    .price-tag {
        display: inline-block;
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%);
        color: #92400E;
        border: 1px solid #FCD34D;
        padding: 0.28rem 0.82rem;
        border-radius: 10px;
        font-size: 1.22rem;
        font-weight: 800;
        margin: 0.35rem 0 0.7rem 0;
    }

    /* Interactive Animated Buttons */
    div.stButton > button {
        border-radius: 12px;
        font-weight: 600;
        padding: 0.6rem 1.25rem;
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid #CBD5E1;
        transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        border-color: #4F46E5;
        color: #4F46E5;
        background: #FFFFFF;
        box-shadow: 0 8px 18px -4px rgba(15, 23, 42, 0.12);
    }
    div.stButton > button:active {
        transform: scale(0.97);
    }
    div.stButton > button[kind="primary"],
    div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(120deg, #4F46E5, #0D9488, #E11D48, #4F46E5);
        background-size: 300% 300%;
        animation: heroColorCycle 24s ease-in-out infinite;
        color: #FFFFFF !important;
        border: none;
    }
    div.stButton > button[kind="primary"]:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px) scale(1.01);
        color: #FFFFFF !important;
    }

    /* Rounded Book Thumbnails with Subtle Zoom */
    [data-testid="stImage"] img {
        border-radius: 12px;
        transition: transform 0.35s ease;
    }
    [data-testid="stVerticalBlockBorderWrapper"]:hover [data-testid="stImage"] img {
        transform: scale(1.02);
    }

    button[data-baseweb="tab"] {
        font-weight: 700 !important;
        font-size: 0.98rem !important;
    }
    </style>
    <div class="ambient-orb-1"></div>
    <div class="ambient-orb-2"></div>
    """,
    unsafe_allow_html=True,
)

# Hero Header
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-pill">Peer-to-Peer Campus Exchange</div>
        <div class="hero-title">📚 CampusSurplus</div>
        <p class="hero-sub">Buy and sell verified used textbooks & study notes directly with students in your college — zero middlemen, zero delivery fees.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- LANDING SCREEN ---
if st.session_state.role is None:
    all_books = [b for b in db.load_books() if b.get("quantity", 0) > 0]
    m1, m2, m3 = st.columns(3, gap="medium")
    m1.metric("Books Listed", f"{len(all_books)} Active")
    m2.metric("Delivery Fee", "₹0 • Campus Meetup")
    m3.metric("Payment Mode", "Cash on Delivery")

    st.write("")
    st.subheader("Get Started")
    col1, col2 = st.columns(2, gap="large")

    with col1:
        with st.container(border=True):
            st.markdown("### 🛒 Buy Textbooks")
            st.write("Search by subject or author and grab semester books at up to 60% off from seniors on campus.")
            st.write("")
            if st.button("Explore Bookstore", type="primary", use_container_width=True):
                st.session_state.role = "buyer"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.markdown("### 📖 Sell Old Books")
            st.write("Finished your exams? List your textbooks with photos in under 2 minutes and earn instant cash.")
            st.write("")
            if st.button("List a Book for Sale", use_container_width=True):
                st.session_state.role = "seller"
                st.rerun()

# --- BUYER FLOW ---
elif st.session_state.role == "buyer":
    top_col1, top_col2 = st.columns([6, 1])
    with top_col1:
        st.markdown("## 🛒 Student Bookstore")
    with top_col2:
        if st.button("⬅ Home", use_container_width=True):
            st.session_state.role = None
            st.session_state.current_user = None
            st.session_state.selected_book = None
            st.session_state.order_confirmed = False
            st.rerun()

    if not st.session_state.current_user:
        _, center_col, _ = st.columns([1, 2, 1])
        with center_col:
            with st.container(border=True):
                st.subheader("Student Profile")
                st.caption("Enter your campus details once to unlock direct seller contact.")
                with st.form("buyer_reg_form"):
                    name = st.text_input("Full Name")
                    phone = st.text_input("Phone Number")
                    college = st.text_input("Current School or College Name")
                    studies = st.text_input("Studies Finished (e.g., 2nd PUC, 1st Year B.Tech)")
                    address = st.text_area("Hostel / Residence Address", height=80)
                    submitted = st.form_submit_button("Continue to Bookstore", use_container_width=True)

                    if submitted:
                        if name and phone and address and college:
                            user_data = {
                                "name": name,
                                "phone": phone,
                                "address": address,
                                "studies": studies,
                                "college": college,
                                "role": "buyer",
                            }
                            db.save_user(user_data)
                            st.session_state.current_user = user_data
                            st.rerun()
                        else:
                            st.error("Please fill in all required fields.")
    else:
        user = st.session_state.current_user
        st.caption(f"Signed in as **{user['name']}** • {user['college']}")

        # Detailed Book View
        if st.session_state.selected_book:
            b = st.session_state.selected_book
            if st.button("⬅ Back to All Books"):
                st.session_state.selected_book = None
                st.session_state.order_confirmed = False
                st.rerun()

            with st.container(border=True):
                img_col, detail_col = st.columns([1.2, 1.5], gap="large")
                with img_col:
                    if b.get("images"):
                        st.image(b["images"][0], use_container_width=True)
                        if len(b["images"]) > 1:
                            thumb_cols = st.columns(len(b["images"]) - 1)
                            for idx, extra_img in enumerate(b["images"][1:]):
                                with thumb_cols[idx]:
                                    st.image(extra_img, use_container_width=True)

                with detail_col:
                    st.markdown(f'<span class="badge">{b["subject"]}</span>', unsafe_allow_html=True)
                    st.markdown(f"## {b['title']}")
                    st.write(f"**Author:** {b['author']}")
                    st.markdown(f'<div class="price-tag">₹{b["price"]}</div>', unsafe_allow_html=True)
                    st.write(f"**Available Stock:** {b['quantity']} copy(s)")
                    st.divider()
                    st.write(f"**Condition & Notes:** {b['description']}")
                    st.write(f"**Seller:** {b['seller_name']}")
                    st.divider()

                    if not st.session_state.order_confirmed:
                        if st.button("Confirm Order (Cash on Delivery)", type="primary", use_container_width=True):
                            db.update_book_quantity(b["id"], b["quantity"] - 1)
                            db.save_order(
                                {
                                    "book_id": b["id"],
                                    "book_title": b["title"],
                                    "buyer_name": user["name"],
                                    "buyer_phone": user["phone"],
                                    "seller_phone": b["seller_phone"],
                                    "seller_name": b["seller_name"],
                                }
                            )
                            st.session_state.order_confirmed = True
                            st.rerun()
                    else:
                        st.balloons()
                        st.success("🎉 Order Confirmed! Coordinate pickup on campus:")
                        st.info(
                            f"**Seller Name:** {b['seller_name']}\n\n"
                            f"**Seller Phone:** {b['seller_phone']}"
                        )

        # Catalog Grid View
        else:
            books = [b for b in db.load_books() if b.get("quantity", 0) > 0]
            subjects = ["All Subjects"] + sorted({b["subject"] for b in books if b.get("subject")})

            f1, f2 = st.columns([3, 1])
            with f1:
                search_query = st.text_input("🔍 Search books", placeholder="Search by title, author, or subject...").lower()
            with f2:
                selected_subject = st.selectbox("Filter by Subject", subjects)

            if selected_subject != "All Subjects":
                books = [b for b in books if b.get("subject") == selected_subject]
            if search_query:
                books = [
                    b
                    for b in books
                    if search_query in b["title"].lower()
                    or search_query in b["author"].lower()
                    or search_query in b["subject"].lower()
                ]

            st.caption(f"Showing **{len(books)}** available book(s)")

            if not books:
                st.info("No matching books found. Try clearing your search filter.")
            else:
                cols = st.columns(3, gap="medium")
                for idx, book in enumerate(books):
                    with cols[idx % 3]:
                        with st.container(border=True):
                            if book.get("images"):
                                st.image(book["images"][0], use_container_width=True)
                            st.markdown(f'<span class="badge">{book["subject"]}</span>', unsafe_allow_html=True)
                            st.markdown(f"#### {book['title']}")
                            st.caption(f"by {book['author']} • Seller: {book['seller_name']}")
                            st.markdown(f'<div class="price-tag">₹{book["price"]}</div>', unsafe_allow_html=True)
                            if st.button("View & Buy", key=f"buy_{book['id']}", use_container_width=True):
                                st.session_state.selected_book = book
                                st.session_state.order_confirmed = False
                                st.rerun()

# --- SELLER FLOW ---
elif st.session_state.role == "seller":
    top_col1, top_col2 = st.columns([6, 1])
    with top_col1:
        st.markdown("## 📖 Seller Dashboard")
    with top_col2:
        if st.button("⬅ Home", use_container_width=True):
            st.session_state.role = None
            st.session_state.current_user = None
            st.rerun()

    tab_sell, tab_manage, tab_orders = st.tabs(
        ["➕ List a New Book", "✏️ Manage My Listings", "📦 Incoming Orders"]
    )

    with tab_sell:
        with st.form("seller_form", clear_on_submit=True):
            c1, c2 = st.columns(2, gap="large")
            with c1:
                st.subheader("Seller Details")
                name = st.text_input("Full Name")
                phone = st.text_input("Phone Number")
                college = st.text_input("Current School or College Name")
                studies = st.text_input("Studies Finished")
                address = st.text_area("Address / Hostel / Residence", height=80)

            with c2:
                st.subheader("Book Details")
                title = st.text_input("Book Title")
                author = st.text_input("Author")
                subject = st.text_input("Subject Name")
                p_col, q_col = st.columns(2)
                with p_col:
                    price = st.number_input("Price (₹)", min_value=0.0, step=10.0)
                with q_col:
                    quantity = st.number_input("Quantity", min_value=1, step=1, value=1)
                description = st.text_area("Condition, Edition & Notes", height=80)

            st.subheader("Book Photos (3 to 8 images)")
            uploaded_files = st.file_uploader(
                "Upload clear photos of front cover, back cover, and sample pages",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
            )

            submitted_seller = st.form_submit_button("Publish Book Listing", use_container_width=True)

            if submitted_seller:
                if not (name and phone and address and college and title and author and subject and description):
                    st.error("Please fill in all required fields.")
                elif not uploaded_files or not (3 <= len(uploaded_files) <= 8):
                    st.error(f"You uploaded {len(uploaded_files) if uploaded_files else 0} photos. Please upload 3 to 8 photos.")
                else:
                    image_paths = []
                    for file in uploaded_files:
                        ext = file.name.split(".")[-1]
                        file_path = os.path.join("uploads", f"{uuid.uuid4()}.{ext}")
                        with open(file_path, "wb") as f:
                            f.write(file.getbuffer())
                        image_paths.append(file_path)

                    db.save_book(
                        {
                            "id": str(uuid.uuid4()),
                            "seller_name": name,
                            "seller_phone": phone,
                            "title": title,
                            "author": author,
                            "subject": subject,
                            "price": price,
                            "quantity": quantity,
                            "description": description,
                            "images": image_paths,
                        }
                    )
                    st.session_state.seller_phone_lookup = phone
                    st.success("✨ Your book is now live in the bookstore!")

    with tab_manage:
        st.subheader("Manage Your Listed Books")
        manage_phone = st.text_input(
            "Enter your registered phone number to load your listings",
            value=st.session_state.seller_phone_lookup,
            key="manage_phone_input",
        )
        if manage_phone:
            st.session_state.seller_phone_lookup = manage_phone
            my_books = [b for b in db.load_books() if b.get("seller_phone") == manage_phone]

            if not my_books:
                st.info("No books found under this phone number.")
            else:
                st.caption(f"Found **{len(my_books)}** listing(s)")
                for book in my_books:
                    with st.container(border=True):
                        col_img, col_edit = st.columns([1, 3], gap="large")
                        with col_img:
                            if book.get("images") and os.path.exists(book["images"][0]):
                                st.image(book["images"][0], use_container_width=True)
                            st.markdown(f'<span class="badge">{book["subject"]}</span>', unsafe_allow_html=True)

                        with col_edit:
                            st.markdown(f"#### {book['title']} *(by {book['author']})*")
                            e1, e2 = st.columns(2)
                            with e1:
                                new_price = st.number_input(
                                    "Price (₹)",
                                    min_value=0.0,
                                    step=10.0,
                                    value=float(book.get("price", 0)),
                                    key=f"price_{book['id']}",
                                )
                            with e2:
                                new_qty = st.number_input(
                                    "Available Stock (0 = Sold Out)",
                                    min_value=0,
                                    step=1,
                                    value=int(book.get("quantity", 0)),
                                    key=f"qty_{book['id']}",
                                )
                            new_desc = st.text_area(
                                "Condition & Notes",
                                value=book.get("description", ""),
                                height=70,
                                key=f"desc_{book['id']}",
                            )

                            btn_save, btn_del = st.columns(2)
                            with btn_save:
                                if st.button("💾 Save Changes", key=f"save_{book['id']}", type="primary", use_container_width=True):
                                    db.update_book(book["id"], new_price, new_qty, new_desc)
                                    st.success(f"Updated '{book['title']}'!")
                                    st.rerun()
                            with btn_del:
                                if st.button("🗑️ Delete Listing", key=f"del_{book['id']}", use_container_width=True):
                                    db.delete_book(book["id"])
                                    st.warning(f"Deleted '{book['title']}'.")
                                    st.rerun()

    with tab_orders:
        st.subheader("Check Buyer Orders")
        check_phone = st.text_input(
            "Enter your registered phone number",
            value=st.session_state.seller_phone_lookup,
            key="orders_phone_input",
        )
        if st.button("View My Orders", type="primary"):
            st.session_state.seller_phone_lookup = check_phone
            orders = db.load_orders()
            my_orders = [o for o in orders if o["seller_phone"] == check_phone]
            if my_orders:
                for ord_item in my_orders:
                    with st.container(border=True):
                        st.markdown(f"#### 📘 {ord_item['book_title']}")
                        st.write(f"**Buyer:** {ord_item['buyer_name']} • **Phone:** {ord_item['buyer_phone']}")
            else:
                st.info("No orders found for this phone number yet.")