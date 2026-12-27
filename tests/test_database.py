from parcel_tracker import database


def test_a_parcel_is_stored_and_found():
    db = database.connect(":memory:")
    parcel_id = database.add_parcel(db, "Ada", "paris", 1.5)

    assert database.get_parcel(db, parcel_id)["recipient"] == "Ada"
    assert [p["id"] for p in database.find_by_recipient(db, "Ada")] == [parcel_id]


def test_events_are_listed_in_order():
    db = database.connect(":memory:")
    parcel_id = database.add_parcel(db, "Ada", "paris", 1.5)
    database.add_event(db, parcel_id, "received")
    database.add_event(db, parcel_id, "delivered")

    assert [e["status"] for e in database.events_of(db, parcel_id)] == ["received", "delivered"]
