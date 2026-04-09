import sqlite3
con = sqlite3.connect("Airline.db")
cur = con.cursor() #execute sql, fetch results, manage database operation
cur.execute(""" create table if not exists users(
            id integer primary key autoincrement,
            fullname varchar(20) not null,
            username varchar(20) unique not null,
            userrole varchar (20) not null,
            password varchar(20) not null,
            remark varchar(20) not null
            )
            """)
# con.commit()
# con.close()

#Flight table for flight details
cur.execute(""" 
            create table if not exists flights(
            id integer primary key autoincrement,
            flight_number varchar(20) unique not null,
            origin varchar(20) not null,
            departure_time varchar(20) not null,
            arrival_time varchar(20) not null,
            destination varchar(50) not null
  )
""")
con.commit()
con.close()