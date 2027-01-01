import sys
from datetime import datetime
from task5_contact_book import (
    load_contacts, save_contacts, add_contact,
    search_contacts, delete_contact,
)


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)

    def flush(self):
        for s in self.streams:
            s.flush()