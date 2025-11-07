from datetime import datetime


class Advertisement:
    def __init__(self, id, title, description, owner):
        self.id = id
        self.title = title
        self.description = description
        self.created_date = datetime.now()
        self.owner = owner

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'created_date': self.created_date.isoformat(),
            'owner': self.owner
        }


class AdvertisementManager:
    def __init__(self):
        self.advertisements = {}
        self.next_id = 1

    def create_advertisement(self, title, description, owner):
        if not title or not description or not owner:
            return None

        ad = Advertisement(self.next_id, title, description, owner)
        self.advertisements[self.next_id] = ad
        self.next_id += 1
        return ad

    def get_advertisement(self, ad_id):
        return self.advertisements.get(ad_id)

    def get_all_advertisements(self):
        return list(self.advertisements.values())

    def update_advertisement(self, ad_id, title=None, description=None, owner=None):
        ad = self.advertisements.get(ad_id)
        if not ad:
            return None

        if title is not None:
            ad.title = title
        if description is not None:
            ad.description = description
        if owner is not None:
            ad.owner = owner

        return ad

    def delete_advertisement(self, ad_id):
        if ad_id in self.advertisements:
            del self.advertisements[ad_id]
            return True
        return False