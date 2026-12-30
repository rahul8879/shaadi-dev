"""Original fictional sample data, inserted only once per database."""
from app.db.connection import connect
from pathlib import Path

def initialize():
    with connect() as db:
        db.executescript(Path(__file__).with_name("schema.sql").read_text())
        if db.execute("SELECT 1 FROM metadata WHERE key='seeded'").fetchone():
            return
        db.executemany("INSERT INTO guests(name,email,phone,side,meal) VALUES (?,?,?,?,?)", [
            ("Ananya Sharma","ananya@example.com","", "bride","vegetarian"),
            ("Rohan Mehta","rohan@example.com","", "groom","vegetarian"),
            ("Meera Rao","meera@example.com","", "bride","vegan"),
            ("Kabir Shah","kabir@example.com","", "groom","vegetarian"),
            ("Isha Verma","isha@example.com","", "bride","vegetarian"),
            ("Dev Patel","dev@example.com","", "groom","non-vegetarian"),
        ])
        db.executemany("INSERT INTO rsvps(guest_id,status,note) VALUES (?,?,?)", [
            (1,"accepted",""),(2,"accepted",""),(3,"pending",""),(4,"pending",""),(5,"declined","Out of town")
        ])
        db.executemany("INSERT INTO vendors(name,category,quote,contact,status) VALUES (?,?,?,?,?)", [
            ("Marigold Catering","Catering",180000,"catering@example.com","booked"),
            ("Ivory Frames","Photography",85000,"photo@example.com","shortlisted"),
            ("Lotus Florals","Decor",65000,"decor@example.com","booked"),
        ])
        db.executemany("INSERT INTO budget(item,category,planned,actual) VALUES (?,?,?,?)", [
            ("Venue","Venue",220000,210000),("Food","Catering",180000,180000),
            ("Flowers","Decor",60000,65000),("Photography","Photography",90000,85000),
        ])
        db.executemany("INSERT INTO seating(guest_id,table_number) VALUES (?,?)", [(1,1),(2,2)])
        db.executemany("INSERT INTO events(title,event_date,event_time,venue,status) VALUES (?,?,?,?,?)", [
            ("Mehendi","2027-02-12","15:00","Garden courtyard","planned"),
            ("Sangeet","2027-02-12","19:00","Main hall","planned"),
            ("Wedding ceremony","2027-02-13","10:30","Lotus pavilion","planned"),
        ])
        db.execute("INSERT INTO metadata VALUES ('seeded','yes')")
