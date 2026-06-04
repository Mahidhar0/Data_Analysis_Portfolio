import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

class DataSimulator:
    def __init__(self, seed=42):
        np.random.seed(seed)
        self.base_date = datetime(2025, 1, 1)

    def generate_sales_data(self, num_records=20000):
        """Generates realistic sales transaction dataset"""
        categories = {
            'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Smartwatch', 'Keyboard', 'Mouse'],
            'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Socks'],
            'Home & Office': ['Desk', 'Office Chair', 'Lamp', 'Bookshelf', 'Planner']
        }
        
        regions = ['North', 'East', 'South', 'West']
        payment_methods = ['Credit Card', 'PayPal', 'Debit Card', 'UPI']
        genders = ['Male', 'Female', 'Other']
        
        product_prices = {
            'Laptop': 65000, 'Smartphone': 35000, 'Headphones': 4500, 'Smartwatch': 8500, 'Keyboard': 2500, 'Mouse': 1200,
            'T-Shirt': 1200, 'Jeans': 2500, 'Jacket': 4500, 'Sneakers': 3800, 'Socks': 400,
            'Desk': 12000, 'Office Chair': 8500, 'Lamp': 1800, 'Bookshelf': 6500, 'Planner': 600
        }
        
        product_margins = {
            'Electronics': 0.45,
            'Clothing': 0.35,
            'Home & Office': 0.30
        }
        
        data = []
        for i in range(num_records):
            order_id = f"ORD{100000 + i}"
            
            # Date simulation with seasonal (December) and weekly trends
            days_offset = np.random.randint(0, 365)
            order_date = self.base_date + timedelta(days=days_offset)
            
            # Weekend boost (Saturdays and Sundays see higher counts and transaction values)
            is_weekend = order_date.weekday() in [5, 6]
            
            # Hourly distribution (peaks during evening hours 5-8 PM)
            hour_probs = np.zeros(24)
            hour_probs[8:17] = 0.05  # working hours
            hour_probs[17:21] = 0.12 # evening peak
            hour_probs[21:24] = 0.04 # late night
            hour_probs[0:8] = 0.01   # early morning
            hour_probs /= hour_probs.sum()
            order_hour = np.random.choice(range(24), p=hour_probs)
            order_date = order_date.replace(hour=order_hour, minute=np.random.randint(0, 60))
            
            # Customer ID (around 3000 unique customers)
            cust_id = f"CUST{1000 + np.random.randint(0, 3000)}"
            
            # Customer demographics
            # Age skewed towards young adults for electronics, older for Home & Office
            category = np.random.choice(list(categories.keys()), p=[0.45, 0.35, 0.20])
            if category == 'Electronics':
                age = int(np.clip(np.random.normal(28, 8), 18, 65))
            else:
                age = int(np.clip(np.random.normal(38, 12), 18, 75))
            
            gender = np.random.choice(genders, p=[0.48, 0.48, 0.04])
            region = np.random.choice(regions)
            payment = np.random.choice(payment_methods, p=[0.35, 0.15, 0.10, 0.40])
            
            product = np.random.choice(categories[category])
            base_price = product_prices[product]
            
            # Apply weekend promotion boost
            promo_boost = 1.0
            if is_weekend and np.random.rand() < 0.6:
                promo_boost = 0.9  # 10% discount on weekend promotions
                discount = np.random.choice([0.10, 0.15, 0.20], p=[0.6, 0.3, 0.1])
            else:
                discount = np.random.choice([0.0, 0.05, 0.10], p=[0.7, 0.2, 0.1])
                
            # Seasonality: December sales boost
            is_december = order_date.month == 12
            dec_boost = 1.25 if is_december else 1.0
            
            # Quantities are higher if discount is higher (price elasticity of demand)
            qty_lambda = 1.2 + (discount * 3) + (0.3 if is_weekend else 0.0)
            quantity = max(1, np.random.poisson(qty_lambda))
            
            sales = base_price * quantity * (1.0 - discount) * dec_boost
            
            # Margin analysis
            margin_rate = product_margins[category]
            cost = base_price * quantity * (1.0 - margin_rate)
            profit = sales - cost
            
            data.append({
                'OrderID': order_id,
                'OrderDate': order_date.strftime('%Y-%m-%d %H:%M:%S'),
                'CustomerID': cust_id,
                'Age': age,
                'Gender': gender,
                'Region': region,
                'PaymentMethod': payment,
                'Category': category,
                'SubCategory': product,
                'Quantity': quantity,
                'UnitPrice': base_price,
                'Discount': discount,
                'Sales': round(sales, 2),
                'Profit': round(profit, 2)
            })
            
        df = pd.DataFrame(data)
        return df

    def generate_healthcare_data(self, num_records=15000):
        """Generates realistic healthcare clinical and metrics dataset"""
        departments = ['Pediatrics', 'Cardiology', 'Oncology', 'General Medicine']
        diagnoses = {
            'Pediatrics': ['Bronchitis', 'Asthma', 'Gastroenteritis', 'Otitis Media'],
            'Cardiology': ['Coronary Artery Disease', 'Heart Failure', 'Arrhythmia', 'Hypertension'],
            'Oncology': ['Breast Cancer', 'Lung Cancer', 'Prostate Cancer', 'Leukemia'],
            'General Medicine': ['Pneumonia', 'Diabetes Type 2', 'Urinary Tract Infection', 'Influenza']
        }
        
        genders = ['Male', 'Female']
        outcomes = ['Fully Recovered', 'Improved', 'Stable', 'Deteriorated']
        
        data = []
        for i in range(num_records):
            patient_id = f"PAT{100000 + i}"
            dept = np.random.choice(departments, p=[0.25, 0.25, 0.15, 0.35])
            
            # Age distributions depending on department
            if dept == 'Pediatrics':
                age = int(np.clip(np.random.normal(8, 4), 1, 17))
                gender = np.random.choice(genders)
            elif dept == 'Cardiology':
                age = int(np.clip(np.random.normal(62, 10), 40, 85))
                gender = np.random.choice(genders, p=[0.58, 0.42]) # skewed male
            elif dept == 'Oncology':
                age = int(np.clip(np.random.normal(55, 12), 18, 85))
                gender = np.random.choice(genders)
            else: # General Medicine
                age = int(np.clip(np.random.normal(45, 18), 18, 85))
                gender = np.random.choice(genders)
                
            diagnosis = np.random.choice(diagnoses[dept])
            
            # Admission Date
            days_offset = np.random.randint(0, 365)
            adm_date = self.base_date + timedelta(days=days_offset)
            is_weekend_adm = adm_date.weekday() in [5, 6]
            
            # Length of Stay (LOS)
            los_lambda = {'Pediatrics': 3.2, 'Cardiology': 6.5, 'Oncology': 10.2, 'General Medicine': 4.5}
            los = max(1, np.random.poisson(los_lambda[dept]))
            discharge_date = adm_date + timedelta(days=los)
            
            # Treatment cost (Weekend admission has 30% higher cost, Oncology/Cardiology are premium)
            base_cost = {'Pediatrics': 18000, 'Cardiology': 85000, 'Oncology': 120000, 'General Medicine': 250000}
            cost_multiplier = 1.3 if is_weekend_adm else 1.0
            treatment_cost = base_cost[dept] * cost_multiplier * (1.0 + np.random.normal(0, 0.15))
            # make length of stay impact cost
            treatment_cost += los * 5000
            
            # Telemedicine Follow-up simulation (highly impactful on readmission)
            telemedicine = np.random.choice([1, 0], p=[0.40, 0.60])
            
            # Patient satisfaction (Pediatrics department has highest: 4.7/5.0)
            if dept == 'Pediatrics':
                sat_score = np.clip(np.random.normal(4.7, 0.3), 1.0, 5.0)
            elif dept == 'Cardiology':
                sat_score = np.clip(np.random.normal(4.2, 0.5), 1.0, 5.0)
            elif dept == 'Oncology':
                sat_score = np.clip(np.random.normal(4.3, 0.6), 1.0, 5.0)
            else:
                sat_score = np.clip(np.random.normal(4.0, 0.7), 1.0, 5.0)
                
            # Readmission Status: Telemedicine reduces follow-up/readmission visits by 45%
            # Early discharges or longer stayed oncology patients have varying readmission rates
            base_readmit_prob = {'Pediatrics': 0.08, 'Cardiology': 0.15, 'Oncology': 0.18, 'General Medicine': 0.10}
            prob = base_readmit_prob[dept]
            if telemedicine == 1:
                prob *= 0.55  # 45% reduction in probability
                
            # Add readmit risk for short stay of severe cases
            if los <= 2 and dept in ['Cardiology', 'Oncology']:
                prob *= 1.5
                
            readmission = np.random.choice([1, 0], p=[min(0.9, prob), 1 - min(0.9, prob)])
            outcome = np.random.choice(outcomes, p=[0.50, 0.30, 0.15, 0.05])
            
            # Staff-to-patient ratio: randomized around 1:4.5
            staff_ratio = round(np.random.normal(4.5, 0.5), 2)
            
            data.append({
                'PatientID': patient_id,
                'Age': age,
                'Gender': gender,
                'Department': dept,
                'AdmissionDate': adm_date.strftime('%Y-%m-%d'),
                'DischargeDate': discharge_date.strftime('%Y-%m-%d'),
                'LengthOfStay': los,
                'Diagnosis': diagnosis,
                'TreatmentCost': round(treatment_cost, 2),
                'TreatmentOutcome': outcome,
                'SatisfactionScore': round(sat_score, 1),
                'TelemedicineFollowUp': telemedicine,
                'Readmitted': readmission,
                'StaffToPatientRatio': staff_ratio
            })
            
        df = pd.DataFrame(data)
        return df

    def generate_sports_data(self, num_records=2500):
        """Generates realistic football analytics and player performance dataset"""
        teams = [
            'Manchester City', 'Arsenal', 'Liverpool', 'Aston Villa', 
            'Tottenham Hotspur', 'Chelsea', 'Manchester United', 'Newcastle United'
        ]
        
        positions = ['Forward', 'Midfielder', 'Defender', 'Goalkeeper']
        
        # Player database for these teams
        player_db = {}
        for team in teams:
            player_db[team] = []
            # 11 players per team
            for p_idx in range(11):
                pos = positions[p_idx // 3] if p_idx < 10 else 'Goalkeeper'
                p_id = f"PLR_{team[:3].upper()}_{10 + p_idx}"
                player_db[team].append({'id': p_id, 'name': f"Player {10 + p_idx}", 'position': pos})
                
        data = []
        match_id_counter = 1
        
        # Simulate matches
        for h_idx, home_team in enumerate(teams):
            for a_idx, away_team in enumerate(teams):
                if home_team == away_team:
                    continue
                    
                match_id = f"MCH{1000 + match_id_counter}"
                match_id_counter += 1
                
                # Proving home-field advantage: Home score is slightly higher on average
                home_goals = np.random.poisson(1.6) # Home advantage
                away_goals = np.random.poisson(1.1)
                
                # Match statistics
                tot_shots = home_goals + away_goals + np.random.randint(5, 20)
                home_shots = int(tot_shots * np.clip(np.random.normal(0.55, 0.08), 0.3, 0.8))
                away_shots = tot_shots - home_shots
                
                home_sot = int(home_shots * np.random.uniform(0.3, 0.5))
                away_sot = int(away_shots * np.random.uniform(0.3, 0.5))
                
                home_possession = int(np.clip(np.random.normal(53, 6), 35, 65))
                away_possession = 100 - home_possession
                
                home_passes = int(home_possession * 9.5)
                away_passes = int(away_possession * 9.5)
                
                home_pass_acc = round(np.random.normal(83, 3), 1)
                away_pass_acc = round(np.random.normal(80, 4), 1)
                
                match_date = self.base_date + timedelta(days=np.random.randint(0, 180))
                
                # Save player level performances for the home team
                for player in player_db[home_team]:
                    # Forward/Midfielder has more goals/assists
                    goals = 0
                    assists = 0
                    if player['position'] == 'Forward':
                        goals = int(np.random.choice([0, 1, 2], p=[0.75, 0.20, 0.05])) if home_goals > 0 else 0
                        assists = int(np.random.choice([0, 1], p=[0.85, 0.15])) if home_goals > 0 else 0
                    elif player['position'] == 'Midfielder':
                        goals = int(np.random.choice([0, 1], p=[0.90, 0.10])) if home_goals > 0 else 0
                        assists = int(np.random.choice([0, 1, 2], p=[0.80, 0.18, 0.02])) if home_goals > 0 else 0
                        
                    # Running distance: Midfielders run the most (10-13km), forwards/defenders (8-11km), GK (4-5km)
                    if player['position'] == 'Midfielder':
                        distance = round(np.random.normal(11.8, 0.8), 2)
                        base_rating = 7.1
                    elif player['position'] == 'Forward':
                        distance = round(np.random.normal(9.8, 1.2), 2)
                        base_rating = 6.8
                    elif player['position'] == 'Defender':
                        distance = round(np.random.normal(9.2, 0.8), 2)
                        base_rating = 6.6
                    else: # Goalkeeper
                        distance = round(np.random.normal(4.5, 0.3), 2)
                        base_rating = 6.3
                        
                    # Player match rating goes up if goals, assists, or positive outcome
                    match_result = 'W' if home_goals > away_goals else ('D' if home_goals == away_goals else 'L')
                    rating_boost = 0.5 if match_result == 'W' else (-0.3 if match_result == 'L' else 0.0)
                    rating_boost += goals * 1.2 + assists * 0.7
                    
                    # Positive correlation between rating and running distance for midfielders
                    if player['position'] == 'Midfielder':
                        rating_boost += (distance - 11.0) * 0.3
                        
                    plr_rating = round(np.clip(base_rating + rating_boost + np.random.normal(0, 0.4), 4.0, 10.0), 1)
                    
                    data.append({
                        'MatchID': match_id,
                        'Date': match_date.strftime('%Y-%m-%d'),
                        'Team': home_team,
                        'Opponent': away_team,
                        'IsHome': 1,
                        'TeamScore': home_goals,
                        'OpponentScore': away_goals,
                        'Possession': home_possession,
                        'Shots': home_shots,
                        'ShotsOnTarget': home_sot,
                        'Passes': home_passes,
                        'PassAccuracy': home_pass_acc,
                        'PlayerID': player['id'],
                        'PlayerName': player['name'],
                        'Position': player['position'],
                        'Goals': goals,
                        'Assists': assists,
                        'RunningDistanceKm': distance,
                        'PlayerRating': plr_rating,
                        'Result': match_result
                    })
                    
                # Save player level performances for the away team
                for player in player_db[away_team]:
                    goals = 0
                    assists = 0
                    if player['position'] == 'Forward':
                        goals = int(np.random.choice([0, 1, 2], p=[0.82, 0.16, 0.02])) if away_goals > 0 else 0
                        assists = int(np.random.choice([0, 1], p=[0.88, 0.12])) if away_goals > 0 else 0
                    elif player['position'] == 'Midfielder':
                        goals = int(np.random.choice([0, 1], p=[0.92, 0.08])) if away_goals > 0 else 0
                        assists = int(np.random.choice([0, 1, 2], p=[0.84, 0.15, 0.01])) if away_goals > 0 else 0
                        
                    if player['position'] == 'Midfielder':
                        distance = round(np.random.normal(11.5, 0.7), 2)
                        base_rating = 6.9
                    elif player['position'] == 'Forward':
                        distance = round(np.random.normal(9.5, 1.0), 2)
                        base_rating = 6.6
                    elif player['position'] == 'Defender':
                        distance = round(np.random.normal(8.9, 0.7), 2)
                        base_rating = 6.4
                    else: # Goalkeeper
                        distance = round(np.random.normal(4.4, 0.2), 2)
                        base_rating = 6.1
                        
                    match_result = 'W' if away_goals > home_goals else ('D' if home_goals == away_goals else 'L')
                    rating_boost = 0.5 if match_result == 'W' else (-0.3 if match_result == 'L' else 0.0)
                    rating_boost += goals * 1.2 + assists * 0.7
                    
                    plr_rating = round(np.clip(base_rating + rating_boost + np.random.normal(0, 0.4), 4.0, 10.0), 1)
                    
                    data.append({
                        'MatchID': match_id,
                        'Date': match_date.strftime('%Y-%m-%d'),
                        'Team': away_team,
                        'Opponent': home_team,
                        'IsHome': 0,
                        'TeamScore': away_goals,
                        'OpponentScore': home_goals,
                        'Possession': away_possession,
                        'Shots': away_shots,
                        'ShotsOnTarget': away_sot,
                        'Passes': away_passes,
                        'PassAccuracy': away_pass_acc,
                        'PlayerID': player['id'],
                        'PlayerName': player['name'],
                        'Position': player['position'],
                        'Goals': goals,
                        'Assists': assists,
                        'RunningDistanceKm': distance,
                        'PlayerRating': plr_rating,
                        'Result': match_result
                    })
                    
        df = pd.DataFrame(data)
        return df

    def generate_financial_data(self, num_days=1000):
        """Generates realistic daily stock prices for multiple sectors"""
        stocks = {
            'TECH_AAPL': {'sector': 'Tech', 'mu': 0.0008, 'vol': 0.015, 'base': 150.0},
            'TECH_MSFT': {'sector': 'Tech', 'mu': 0.0009, 'vol': 0.014, 'base': 250.0},
            'FIN_JPM': {'sector': 'Finance', 'mu': 0.0004, 'vol': 0.016, 'base': 130.0},
            'HLTH_JNJ': {'sector': 'Healthcare', 'mu': 0.0003, 'vol': 0.010, 'base': 160.0},
            'ENGY_XOM': {'sector': 'Energy', 'mu': 0.0002, 'vol': 0.022, 'base': 80.0}
        }
        
        data = []
        for symbol, info in stocks.items():
            current_price = info['base']
            sector = info['sector']
            mu = info['mu']
            vol = info['vol']
            
            # Multi-year daily simulations
            # We want Tech sector to perform strongly (bullish signal)
            if sector == 'Tech':
                mu += 0.0003 # Boost Tech performance
                
            dates = [self.base_date + timedelta(days=d) for d in range(num_days)]
            
            # Generate prices
            prices = []
            returns = []
            for d_idx, date in enumerate(dates):
                # Daily return with standard normal component
                ret = mu + np.random.normal(0, vol)
                # Volatility clustering (GARCH-like approximation)
                if len(returns) > 0 and abs(returns[-1]) > 1.5 * vol:
                    ret = mu + np.random.normal(0, vol * 1.5)
                    
                current_price *= (1 + ret)
                prices.append(current_price)
                returns.append(ret)
                
            df_stock = pd.DataFrame({
                'Date': [d.strftime('%Y-%m-%d') for d in dates],
                'Symbol': symbol.split('_')[1],
                'Sector': sector,
                'Close': prices,
                'DailyReturn': returns
            })
            
            # Generate Moving Averages (SMA 20, SMA 50) and RSI
            df_stock['SMA_20'] = df_stock['Close'].rolling(window=20).mean()
            df_stock['SMA_50'] = df_stock['Close'].rolling(window=50).mean()
            
            # RSI Calculation
            delta = df_stock['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / (loss + 1e-9)
            df_stock['RSI'] = 100 - (100 / (1 + rs))
            
            # Fill NaNs with sensible defaults
            df_stock['SMA_20'] = df_stock['SMA_20'].bfill()
            df_stock['SMA_50'] = df_stock['SMA_50'].bfill()
            df_stock['RSI'] = df_stock['RSI'].fillna(50)
            
            # High, Low, Open, Volume
            df_stock['Open'] = df_stock['Close'].shift(1) * (1 + np.random.normal(0, 0.002, num_days))
            df_stock['Open'] = df_stock['Open'].fillna(df_stock['Close'] / (1 + df_stock['DailyReturn']))
            df_stock['High'] = df_stock[['Open', 'Close']].max(axis=1) * (1 + abs(np.random.normal(0, 0.005, num_days)))
            df_stock['Low'] = df_stock[['Open', 'Close']].min(axis=1) * (1 - abs(np.random.normal(0, 0.005, num_days)))
            
            base_vol = {'Tech': 5000000, 'Finance': 3500000, 'Healthcare': 2000000, 'Energy': 4000000}
            # Volume goes up on high returns or volatility (trading activity increases)
            df_stock['Volume'] = (base_vol[sector] * (1 + abs(df_stock['DailyReturn']) * 10) * np.random.uniform(0.7, 1.3, num_days)).astype(int)
            
            # Reorder columns
            df_stock = df_stock[['Date', 'Symbol', 'Sector', 'Open', 'High', 'Low', 'Close', 'Volume', 'DailyReturn', 'SMA_20', 'SMA_50', 'RSI']]
            data.append(df_stock)
            
        df = pd.concat(data, ignore_index=True)
        return df

    def generate_ecommerce_data(self, num_sessions=20000):
        """Generates realistic E-commerce web shopper transactions and session funnel data"""
        referrers = ['Google Search', 'Social Media', 'Direct', 'Affiliate', 'Email Newsletter']
        devices = ['Mobile', 'Desktop', 'Tablet']
        
        categories = ['Electronics', 'Fashion', 'Home & Living', 'Beauty', 'Books']
        
        data = []
        for i in range(num_sessions):
            session_id = f"SESS{100000 + i}"
            cust_id = f"CUST{1000 + np.random.randint(0, 4000)}"
            
            # Session features
            referrer = np.random.choice(referrers, p=[0.40, 0.25, 0.20, 0.10, 0.05])
            device = np.random.choice(devices, p=[0.60, 0.32, 0.08])
            
            # Conversion Funnel Simulation
            # Referrer affects conversion: Email and Direct have higher conversion rates
            base_prob = {'Google Search': 0.05, 'Social Media': 0.03, 'Direct': 0.08, 'Affiliate': 0.04, 'Email Newsletter': 0.10}
            ref_prob = base_prob[referrer]
            
            # Mobile has slightly lower conversion rate than desktop but higher volume
            dev_multiplier = {'Mobile': 0.8, 'Desktop': 1.2, 'Tablet': 0.9}
            conv_prob = ref_prob * dev_multiplier[device]
            
            # Cart addition is intermediate step
            cart_prob = conv_prob * 3.5
            
            # Time spent (seconds) & Pages viewed (highly correlated)
            pages_viewed = max(1, np.random.poisson(2.5 + cart_prob * 10))
            time_spent = int(pages_viewed * np.random.uniform(30, 80) + (np.random.exponential(120) if cart_prob > 0.1 else 0))
            
            cart_added = 1 if np.random.rand() < cart_prob else 0
            
            purchase = 0
            purchase_val = 0.0
            prod_viewed = ''
            
            if cart_added == 1:
                # Purchase decision
                purchase = 1 if np.random.rand() < (conv_prob / cart_prob) else 0
                if purchase == 1:
                    category = np.random.choice(categories, p=[0.30, 0.35, 0.15, 0.10, 0.10])
                    # Ticket sizes: Electronics (12000), Fashion (2500), Home (5500), Beauty (1500), Books (600)
                    prices = {'Electronics': 12000, 'Fashion': 2500, 'Home & Living': 5500, 'Beauty': 1500, 'Books': 600}
                    purchase_val = round(prices[category] * np.random.uniform(0.8, 2.5), 2)
                    prod_viewed = category
            
            if not prod_viewed:
                prod_viewed = np.random.choice(categories)
                
            # Session Date
            days_offset = np.random.randint(0, 365)
            sess_date = self.base_date + timedelta(days=days_offset)
            
            data.append({
                'SessionID': session_id,
                'CustomerID': cust_id,
                'SessionDate': sess_date.strftime('%Y-%m-%d %H:%M:%S'),
                'Referrer': referrer,
                'DeviceType': device,
                'PagesViewed': pages_viewed,
                'TimeSpentSeconds': time_spent,
                'CartAdded': cart_added,
                'Purchased': purchase,
                'PurchaseValue': purchase_val,
                'ProductCategoryViewed': prod_viewed
            })
            
        df = pd.DataFrame(data)
        return df

if __name__ == "__main__":
    # Create the output directories if running locally for quick testing
    os.makedirs("d:/Data_Analysis_Portfolio/datasets", exist_ok=True)
    sim = DataSimulator()
    print("Testing Retail Data Gen...")
    sales_df = sim.generate_sales_data(2000)
    print("Generated retail shape:", sales_df.shape)
