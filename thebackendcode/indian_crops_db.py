import sqlite3
import os

class IndianCropsDatabase:
    def __init__(self, db_file='indian_crops.db'):
        """Initialize the database connection"""
        self.db_file = db_file
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Connect to the SQLite database"""
        try:
            self.conn = sqlite3.connect(self.db_file)
            self.cursor = self.conn.cursor()
            print(f"Successfully connected to {self.db_file}")
        except sqlite3.Error as e:
            print(f"Error connecting to database: {e}")
    
    def close(self):
        """Close the database connection"""
        if self.conn:
            self.conn.close()
            print("Database connection closed")
    
    def create_tables(self):
        """Create the necessary tables if they don't exist"""
        try:
            # Crops table
            self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS crops (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                scientific_name TEXT,
                description TEXT,
                growing_season TEXT,
                average_yield_per_hectare REAL,
                cultivation_regions TEXT
            )
            ''')
            
            # Soil types table
            self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS soil_types (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                ph_min REAL,
                ph_max REAL,
                texture TEXT,
                drainage TEXT
            )
            ''')
            
            # Weather conditions table
            self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_conditions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                condition_name TEXT NOT NULL,
                temperature_min_celsius REAL,
                temperature_max_celsius REAL,
                humidity_min_percent REAL,
                humidity_max_percent REAL,
                rainfall_min_mm REAL,
                rainfall_max_mm REAL,
                description TEXT
            )
            ''')
            
            # Irrigation requirements table
            self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS irrigation_requirements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                crop_id INTEGER,
                soil_id INTEGER,
                weather_id INTEGER,
                water_requirement_mm_per_day REAL,
                irrigation_frequency_days INTEGER,
                irrigation_method TEXT,
                additional_notes TEXT,
                FOREIGN KEY (crop_id) REFERENCES crops (id),
                FOREIGN KEY (soil_id) REFERENCES soil_types (id),
                FOREIGN KEY (weather_id) REFERENCES weather_conditions (id)
            )
            ''')
            
            self.conn.commit()
            print("Tables created successfully")
        except sqlite3.Error as e:
            print(f"Error creating tables: {e}")
    
    def add_crop(self, name, scientific_name=None, description=None, growing_season=None, 
                 average_yield_per_hectare=None, cultivation_regions=None):
        """Add a new crop to the database"""
        try:
            self.cursor.execute('''
            INSERT INTO crops (name, scientific_name, description, growing_season, 
                             average_yield_per_hectare, cultivation_regions)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (name, scientific_name, description, growing_season, 
                  average_yield_per_hectare, cultivation_regions))
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding crop: {e}")
            return None
    
    def add_soil_type(self, name, description=None, ph_min=None, ph_max=None, 
                      texture=None, drainage=None):
        """Add a new soil type to the database"""
        try:
            self.cursor.execute('''
            INSERT INTO soil_types (name, description, ph_min, ph_max, texture, drainage)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (name, description, ph_min, ph_max, texture, drainage))
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding soil type: {e}")
            return None
    
    def add_weather_condition(self, condition_name, temp_min=None, temp_max=None, 
                             humidity_min=None, humidity_max=None, rainfall_min=None, 
                             rainfall_max=None, description=None):
        """Add a new weather condition to the database"""
        try:
            self.cursor.execute('''
            INSERT INTO weather_conditions (condition_name, temperature_min_celsius, 
                                         temperature_max_celsius, humidity_min_percent, 
                                         humidity_max_percent, rainfall_min_mm, 
                                         rainfall_max_mm, description)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (condition_name, temp_min, temp_max, humidity_min, humidity_max, 
                  rainfall_min, rainfall_max, description))
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding weather condition: {e}")
            return None
    
    def add_irrigation_requirement(self, crop_id, soil_id, weather_id, 
                                  water_requirement_mm_per_day, irrigation_frequency_days=None, 
                                  irrigation_method=None, additional_notes=None):
        """Add irrigation requirements for a specific crop, soil, and weather combination"""
        try:
            self.cursor.execute('''
            INSERT INTO irrigation_requirements (crop_id, soil_id, weather_id, 
                                              water_requirement_mm_per_day, 
                                              irrigation_frequency_days, 
                                              irrigation_method, additional_notes)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (crop_id, soil_id, weather_id, water_requirement_mm_per_day, 
                  irrigation_frequency_days, irrigation_method, additional_notes))
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error adding irrigation requirement: {e}")
            return None
    
    def get_crops(self):
        """Get all crops from the database"""
        try:
            self.cursor.execute("SELECT * FROM crops")
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error retrieving crops: {e}")
            return []
    
    def get_soil_types(self):
        """Get all soil types from the database"""
        try:
            self.cursor.execute("SELECT * FROM soil_types")
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error retrieving soil types: {e}")
            return []
    
    def get_weather_conditions(self):
        """Get all weather conditions from the database"""
        try:
            self.cursor.execute("SELECT * FROM weather_conditions")
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error retrieving weather conditions: {e}")
            return []
    
    def get_irrigation_requirements(self, crop_id=None, soil_id=None, weather_id=None):
        """Get irrigation requirements based on filters"""
        try:
            query = "SELECT * FROM irrigation_requirements"
            params = []
            conditions = []
            
            if crop_id is not None:
                conditions.append("crop_id = ?")
                params.append(crop_id)
            
            if soil_id is not None:
                conditions.append("soil_id = ?")
                params.append(soil_id)
            
            if weather_id is not None:
                conditions.append("weather_id = ?")
                params.append(weather_id)
            
            if conditions:
                query += " WHERE " + " AND ".join(conditions)
            
            self.cursor.execute(query, params)
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error retrieving irrigation requirements: {e}")
            return []
    
    def get_crop_irrigation_details(self, crop_name=None):
        """Get detailed irrigation information for a crop including soil and weather details"""
        try:
            query = '''
            SELECT c.name as crop_name, c.growing_season, s.name as soil_type, 
                   s.texture, s.drainage, w.condition_name as weather_condition, 
                   w.temperature_min_celsius, w.temperature_max_celsius, 
                   w.rainfall_min_mm, w.rainfall_max_mm, 
                   ir.water_requirement_mm_per_day, ir.irrigation_frequency_days, 
                   ir.irrigation_method, ir.additional_notes
            FROM irrigation_requirements ir
            JOIN crops c ON ir.crop_id = c.id
            JOIN soil_types s ON ir.soil_id = s.id
            JOIN weather_conditions w ON ir.weather_id = w.id
            '''
            
            params = []
            if crop_name is not None:
                query += " WHERE c.name LIKE ?"
                params.append(f"%{crop_name}%")
            
            self.cursor.execute(query, params)
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error retrieving crop irrigation details: {e}")
            return []

# Function to populate the database with sample Indian crop data
def populate_sample_data(db):
    # Add crops
    rice_id = db.add_crop(
        "Rice (Paddy)", 
        "Oryza sativa", 
        "A staple food crop in India, grown in various states", 
        "Kharif (June-November)", 
        4.0, 
        "West Bengal, Uttar Pradesh, Punjab, Tamil Nadu, Andhra Pradesh"
    )
    
    wheat_id = db.add_crop(
        "Wheat", 
        "Triticum aestivum", 
        "Second most important cereal crop in India", 
        "Rabi (November-April)", 
        3.2, 
        "Uttar Pradesh, Punjab, Haryana, Madhya Pradesh, Rajasthan"
    )
    
    cotton_id = db.add_crop(
        "Cotton", 
        "Gossypium hirsutum", 
        "Important cash crop in India", 
        "Kharif (May-November)", 
        0.5, 
        "Gujarat, Maharashtra, Telangana, Andhra Pradesh, Punjab"
    )
    
    sugarcane_id = db.add_crop(
        "Sugarcane", 
        "Saccharum officinarum", 
        "Major source of sugar, jaggery and ethanol", 
        "Year-round (12-18 months crop)", 
        80.0, 
        "Uttar Pradesh, Maharashtra, Karnataka, Tamil Nadu, Bihar"
    )
    
    # Add soil types
    alluvial_id = db.add_soil_type(
        "Alluvial Soil", 
        "Fertile soil found in river basins and deltas", 
        6.0, 8.0, 
        "Loamy", 
        "Moderate to good"
    )
    
    black_id = db.add_soil_type(
        "Black Soil (Regur)", 
        "Rich in clay, iron, calcium and magnesium", 
        7.5, 8.5, 
        "Clayey", 
        "Poor"
    )
    
    red_id = db.add_soil_type(
        "Red Soil", 
        "Derived from weathering of ancient crystalline rocks", 
        5.5, 6.5, 
        "Sandy to loamy", 
        "Good"
    )
    
    laterite_id = db.add_soil_type(
        "Laterite Soil", 
        "Leached soil with high iron and aluminum content", 
        5.0, 6.0, 
        "Gravelly", 
        "Excessive"
    )
    
    # Add weather conditions
    monsoon_id = db.add_weather_condition(
        "Monsoon", 
        25.0, 35.0, 
        70.0, 90.0, 
        150.0, 300.0, 
        "Warm and wet conditions during southwest monsoon (June-September)"
    )
    
    winter_id = db.add_weather_condition(
        "Winter", 
        5.0, 25.0, 
        40.0, 70.0, 
        5.0, 50.0, 
        "Cool and dry conditions (November-February)"
    )
    
    summer_id = db.add_weather_condition(
        "Summer", 
        30.0, 45.0, 
        20.0, 50.0, 
        0.0, 20.0, 
        "Hot and dry conditions (March-May)"
    )
    
    # Add irrigation requirements
    # Rice irrigation requirements
    db.add_irrigation_requirement(
        rice_id, alluvial_id, monsoon_id, 
        8.0, 1, 
        "Flood irrigation", 
        "Requires standing water for most of its growing period"
    )
    
    db.add_irrigation_requirement(
        rice_id, alluvial_id, summer_id, 
        12.0, 1, 
        "Flood irrigation", 
        "Higher water requirement during summer"
    )
    
    # Wheat irrigation requirements
    db.add_irrigation_requirement(
        wheat_id, alluvial_id, winter_id, 
        4.0, 7, 
        "Furrow irrigation", 
        "Critical irrigation stages: crown root initiation, tillering, jointing, flowering, and grain filling"
    )
    
    db.add_irrigation_requirement(
        wheat_id, black_id, winter_id, 
        5.0, 6, 
        "Sprinkler irrigation", 
        "Black soil retains moisture but requires more frequent irrigation"
    )
    
    # Cotton irrigation requirements
    db.add_irrigation_requirement(
        cotton_id, black_id, monsoon_id, 
        5.0, 10, 
        "Drip irrigation", 
        "Sensitive to waterlogging; requires good drainage"
    )
    
    db.add_irrigation_requirement(
        cotton_id, red_id, summer_id, 
        7.0, 5, 
        "Drip irrigation", 
        "Higher water requirement in red soil during summer"
    )
    
    # Sugarcane irrigation requirements
    db.add_irrigation_requirement(
        sugarcane_id, alluvial_id, summer_id, 
        10.0, 7, 
        "Furrow irrigation", 
        "High water requirement crop; critical during formative phase"
    )
    
    db.add_irrigation_requirement(
        sugarcane_id, black_id, winter_id, 
        6.0, 10, 
        "Drip irrigation", 
        "Water-saving irrigation method recommended for sugarcane in black soils"
    )
    
    print("Sample data populated successfully")

# Example usage
def main():
    # Create database instance
    db = IndianCropsDatabase()
    
    # Populate with sample data
    populate_sample_data(db)
    
    # Example queries
    print("\nAll Crops:")
    crops = db.get_crops()
    for crop in crops:
        print(f"ID: {crop[0]}, Name: {crop[1]}, Scientific Name: {crop[2]}")
    
    print("\nIrrigation Details for Rice:")
    rice_details = db.get_crop_irrigation_details("Rice")
    for detail in rice_details:
        print(f"Crop: {detail[0]}, Soil: {detail[2]}, Weather: {detail[5]}")
        print(f"Water Requirement: {detail[10]} mm/day, Frequency: every {detail[11]} days")
        print(f"Method: {detail[12]}")
        print(f"Notes: {detail[13]}\n")
    
    # Close the database connection
    db.close()

if __name__ == "__main__":
    main()