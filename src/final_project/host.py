class Host:
    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area
        self.assets = {place.place_id}

    def update_profits(self):
        for pid in self.assets:
            place = self.city.places[pid]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        # ORIGINAL RULE (V0): no limit, a host could keep buying places forever.
        #   (there was no check here: every host always looked for opportunities)
        #
        # MODIFIED RULE (V1): a host that already owns max_assets places
        # makes no bids. If city.max_assets is None, the original rule applies.
        max_assets = self.city.max_assets
        if max_assets is not None and len(self.assets) >= max_assets:
            return []

        opportunities = set()
        for pid in self.assets:
            place = self.city.places[pid]
            for neighbour_id in place.neighbours:
                if neighbour_id not in self.assets:
                    opportunities.add(neighbour_id)

        bids = []
        for pid in opportunities:
            place = self.city.places[pid]
            latest_step = max(place.price.keys())
            ask_price = place.price[latest_step]

            if self.profits >= ask_price:
                bid = {
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': self.profits
                }
                bids.append(bid)

        return bids