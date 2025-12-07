from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
import os
from datetime import datetime

class DatabaseManager:
    def __init__(self):
        self.client = None
        self.db = None
        self.collection = None
        self.is_connected = False
        
        # Load URI from env or use local default (mostly for testing)
        self.uri = os.environ.get('MONGO_URI')
        
        if self.uri:
            self._connect()
        else:
            print("Warning: MONGO_URI not set. Database features disabled.")

    def _connect(self):
        try:
            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)
            # Trigger a connection check
            self.client.admin.command('ping')
            self.db = self.client.get_database('footfall_db')
            self.collection = self.db.footfall_logs
            self.is_connected = True
            print("Successfully connected to MongoDB.")
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"Failed to connect to MongoDB: {e}")
            self.is_connected = False

    def insert_record(self, total_count, zone_data):
        if not self.is_connected:
            return

        try:
            record = {
                'timestamp': datetime.utcnow(),
                'total_count': total_count,
                'zones': zone_data,
                'meta': {
                    'server_id': os.environ.get('RENDER_SERVICE_ID', 'local')
                }
            }
            self.collection.insert_one(record)
            print("Data saved to MongoDB.")
        except Exception as e:
            print(f"Error saving to DB: {e}")

# Global instance
db = DatabaseManager()
