import random
from datetime import datetime
from faker import Faker
from core.models import Transaction, UserProfile

fake = Faker('en_IN')

def generate_users(count: int = 50) -> list[UserProfile]:
    """Generates a pool of synthetic UserProfiles for BFSI standards."""
    users = []
    categories = ["Groceries", "Jewelry", "Fuel", "Travel", "Dining"]
    cities = ["Mumbai", "Delhi", "Bangalore", "Pune", "Chennai"]
    
    for _ in range(count):
        risk = random.choices(["low", "medium", "high"], weights=[0.7, 0.2, 0.1])[0]
        num_categories = random.randint(2, 5)
        user_categories = random.sample(categories, num_categories)
        avg_amount = round(random.uniform(500.0, 15000.0) if risk == "low" else random.uniform(5000.0, 50000.0), 2)
        
        user = UserProfile(
            name=fake.name(),
            home_city=random.choice(cities),
            typical_categories=user_categories,
            avg_transaction_amount=avg_amount,
            risk_profile=risk
        )
        users.append(user)
    return users

def generate_transactions(count: int = 1000, users: list[UserProfile] = None) -> list[Transaction]:
    """Generates synthetic banking data utilizing mapped Faker components."""
    transactions = []
    categories = ["Groceries", "Jewelry", "Fuel", "Travel", "Dining"]
    cities = ["Mumbai", "Delhi", "Bangalore", "Pune", "Chennai"]
    
    if not users:
        users = generate_users(50)
    
    for _ in range(count):
        transfer_type = random.choice(['POS', 'ONLINE'])
        user = random.choice(users)
        
        is_suspicious = random.random() < 0.04
        
        if is_suspicious:
            pattern = random.choices(["high_value_jewelry", "cross_city", "high_combo", "night_tx"], weights=[0.035, 0.10, 0.065, 0.80])[0]
            if pattern == "high_value_jewelry":
                # Critical (100)
                merchant_category = "Jewelry"
                amount = round(random.uniform(250000.0, 500000.0), 2)
                location_city = user.home_city
                hour = random.randint(10, 18)
            elif pattern == "cross_city":
                # High (60): Geo (25) + High Value (35)
                merchant_category = random.choice(categories)
                amount = max(50001.0, round(user.avg_transaction_amount * 4, 2))
                if amount > user.avg_transaction_amount * 9:
                    amount = round(user.avg_transaction_amount * 8, 2)
                other_cities = [c for c in cities if c != user.home_city]
                location_city = random.choice(other_cities) if other_cities else "Unknown"
                hour = random.randint(10, 18)
            elif pattern == "high_combo":
                # High (55): Category (20) + Geo (25) + Hours (10)
                other_categories = [c for c in categories if c not in user.typical_categories]
                merchant_category = random.choice(other_categories) if other_categories else "Crypto"
                amount = round(user.avg_transaction_amount * random.uniform(0.5, 1.5), 2)
                other_cities = [c for c in cities if c != user.home_city]
                location_city = random.choice(other_cities) if other_cities else "Unknown"
                hour = random.randint(0, 5)
            else: # night_tx
                # Medium (30): Hours (10) + Category (20)
                other_categories = [c for c in categories if c not in user.typical_categories]
                merchant_category = random.choice(other_categories) if other_categories else "Crypto"
                amount = round(user.avg_transaction_amount * random.uniform(0.5, 1.5), 2)
                location_city = user.home_city
                hour = random.randint(0, 5)
                
            # Random specific triggers for older rules ensuring coverage
            if random.random() < 0.1: location_city = "Unknown"
        else:
            merchant_category = random.choice(user.typical_categories) if user.typical_categories else random.choice(categories)
            amount = round(user.avg_transaction_amount * random.uniform(0.5, 1.5), 2)
            location_city = user.home_city
            hour = random.randint(6, 23)
            
        # Velocity triggering mock (99 string limit)
        term_id = fake.pystr(min_chars=3, max_chars=5) if transfer_type == 'POS' else None

        minute = random.randint(0, 59)
        base_time = datetime.now().replace(hour=hour, minute=minute)
        
        ip_addr = fake.ipv4() if transfer_type == 'ONLINE' else None
        merch_code = fake.pystr(min_chars=5, max_chars=8) if transfer_type == 'POS' else None
                
        tx = Transaction(
            user_id=user.user_id if user and user.user_id else None,
            amount_inr=amount,
            transaction_timestamp=base_time,
            transfer_type=transfer_type,
            merchant_category=merchant_category,
            merchant_code=merch_code,
            terminal_id=term_id,
            ip_address=ip_addr,
            location_city=location_city
        )
        if not user.user_id:
            # For testing with unsaved users
            tx.user = user
        transactions.append(tx)
        
    return transactions
