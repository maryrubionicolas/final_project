
import pandas as pd

from .place import Place
from .host import Host


class City:

    def __init__(self, size, area_rates, max_assets=None):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        # Maximum number of places one host can own.
        # None = original rule (V0, no limit); 2 = modified rule (V1)
        self.max_assets = max_assets

    def initialize(self):

        # Create all places in the city
        self.places = []

        for i in range(self.size ** 2):
            place = Place(i, i, self)
            self.places.append(place)

        # Set up each place
        for place in self.places:
            place.setup()

        # Create one host for each place
        self.hosts = []

        for place in self.places:
            host = Host(place.host_id, place, self)
            self.hosts.append(host)

    def approve_bids(self, bids):

        # Return an empty list if there are no bids
        if len(bids) == 0:
            return []

        # Sort bids by spread in descending order
        df = pd.DataFrame(bids)

        df = df.sort_values(
            by="spread",
            ascending=False
        )

        transactions = []
        used_buyers = set()
        sold_places = set()

        # Each buyer can buy only one place
        # Each place can be sold only once
        for bid in df.to_dict("records"):

            buyer = bid["buyer_id"]
            place = bid["place_id"]

            if buyer not in used_buyers and place not in sold_places:

                transactions.append(bid)

                used_buyers.add(buyer)
                sold_places.add(place)

        return transactions

    def execute_transactions(self, transactions):

        for transaction in transactions:

            buyer = self.hosts[transaction["buyer_id"]]
            seller = self.hosts[transaction["seller_id"]]
            place = self.places[transaction["place_id"]]

            price = transaction["bid_price"]

            # Transfer money
            buyer.profits -= price
            seller.profits += price

            # Transfer ownership
            buyer.assets.add(place.place_id)
            seller.assets.remove(place.place_id)

            # Update owner and transaction history
            place.host_id = buyer.host_id
            place.price[self.step] = price

    def clear_market(self):

        # Collect all bids from hosts
        bids = []

        for host in self.hosts:
            bids.extend(host.make_bids())

        # Approve valid transactions
        transactions = self.approve_bids(bids)

        # Execute approved transactions
        if transactions:
            self.execute_transactions(transactions)

        return transactions

    def iterate(self):

        # Move to the next month
        self.step += 1

        # Update occupancy of each place
        for place in self.places:
            place.update_occupancy()

        # Update profits of each host
        for host in self.hosts:
            host.update_profits()

        # Clear the property market
        transactions = self.clear_market()

        return transactions
