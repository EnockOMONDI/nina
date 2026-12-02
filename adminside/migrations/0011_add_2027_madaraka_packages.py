from datetime import date
from decimal import Decimal
from html import escape

from django.db import migrations


PACKAGES = [
    {
        "title": "3 DAYS SALT LICK SAFARI LODGE MADARAKA EXPRESS PACKAGE - 2027",
        "slug": "3-days-salt-lick-safari-lodge-madaraka-express-package-2027",
        "duration": "3 Days / 2 Nights",
        "location": "Salt Lick Safari Lodge, Taita Hills",
        "description": "<p>A three-day Madaraka Express safari to Salt Lick Safari Lodge with Taita Hills game drives, wildlife viewing, World War I history, and a conservation visit.</p>",
        "image_url": "https://images.unsplash.com/photo-1549366021-9f761d040a94?auto=format&fit=crop&w=1800&q=80",
        "price": Decimal("720.00"),
        "start_date": date(2027, 1, 2),
        "end_date": date(2028, 1, 1),
        "starting_price_note": "Starting from USD 720 per person sharing in a double room.",
        "hotels": [("Salt Lick Safari Lodge", 2, True)],
        "inclusions": "\n".join([
            "Two nights full-board accommodation",
            "Accommodation including all-day drinking water",
            "Return first-class train tickets",
            "Shared return transfers from Voi",
            "Game drives and sanctuary entry fees",
            "World War I talk and visit to the artifacts museum",
            "Visit to Taita Hills Wildlife Education Centre",
        ]),
        "exclusions": "\n".join([
            "Tips",
            "Laundry",
            "Beverages",
            "Items of a personal nature",
            "Any other extras not detailed",
        ]),
        "itinerary": [
            (1, "Nairobi - Salt Lick Safari Lodge", "Take the morning train to Voi, transfer to the lodge, have lunch, visit the artifacts museum, and enjoy an afternoon game drive."),
            (2, "Full day at Salt Lick Safari Lodge", "Enjoy an early morning game drive, waterhole viewing through the tunnel, and a visit to Taita Hills Wildlife Education Centre."),
            (3, "Salt Lick Safari Lodge - Nairobi", "Take an early morning game drive, check out after breakfast, transfer to the station, and return to Nairobi by train."),
        ],
        "pricing_table_html": """<h4>Park View Rooms</h4><table><thead><tr><th>Season</th><th>Single</th><th>Double</th><th>Triple</th></tr></thead><tbody><tr><td>02 Jan-31 Mar, 01 Jul-01 Jan 2028</td><td>885</td><td>720</td><td>580</td></tr><tr><td>01 Apr-17 Apr, 22 Apr-30 Jun</td><td>635</td><td>635</td><td>530</td></tr></tbody></table><h4>Waterhole Rooms</h4><table><thead><tr><th>Season</th><th>Single</th><th>Double</th></tr></thead><tbody><tr><td>02 Jan-31 Mar, 01 Jul-01 Jan 2028</td><td>920</td><td>745</td></tr><tr><td>01 Apr-17 Apr, 22 Apr-30 Jun</td><td>660</td><td>660</td></tr></tbody></table>""",
    },
    {
        "title": "3 DAYS SERENA KILIAMBO MADARAKA EXPRESS - 2027",
        "slug": "3-days-serena-kiliambo-madaraka-express-2027",
        "duration": "3 Days / 2 Nights",
        "location": "Tsavo West and Amboseli National Parks",
        "description": "<p>A three-day Madaraka Express safari linking Tsavo West and Amboseli with game drives, a Kilaguni nature walk, a bush barbecue, and Mount Kilimanjaro views.</p>",
        "image_url": "https://images.unsplash.com/photo-1549366021-9f761d040a94?auto=format&fit=crop&w=1800&q=80",
        "price": Decimal("1075.00"),
        "start_date": date(2027, 1, 2),
        "end_date": date(2027, 12, 22),
        "starting_price_note": "Starting from USD 1,075 per person sharing in a double room.",
        "hotels": [("Kilaguni Serena Safari Lodge", 1, True), ("Amboseli Serena Safari Lodge", 1, False)],
        "inclusions": "\n".join([
            "Two nights accommodation in a double room",
            "Full-board accommodation while on safari",
            "Return first-class SGR train tickets",
            "Transfer from Tsavo West to Amboseli",
            "Daily shared game drives",
            "Bush barbecue dinner at Amboseli Serena Safari Lodge",
            "Nature walk at Kilaguni Serena",
            "All park entrance fees including government taxes",
            "English-speaking professional driver guide",
            "Bottled water while on safari",
            "Personalized service",
        ]),
        "exclusions": "\n".join([
            "Tips",
            "Laundry",
            "Beverages",
            "Items of a personal nature",
            "Any other extras not detailed",
        ]),
        "itinerary": [
            (1, "Nairobi - Tsavo West National Park", "Take the morning train to Mtito Andei, transfer to Kilaguni Serena Safari Lodge, and enjoy lunch followed by an afternoon or evening game drive."),
            (2, "Tsavo West National Park - Amboseli National Park", "Transfer to Amboseli after breakfast, enjoy an afternoon or evening game drive with Mount Kilimanjaro views, and finish with a sundowner."),
            (3, "Amboseli National Park - Nairobi", "Check out after an early breakfast, transfer to the train station, and return to Nairobi for onward transfer or drop-off."),
        ],
        "pricing_table_html": """<table><thead><tr><th>Validity</th><th>Double room</th></tr></thead><tbody><tr><td>02 Jan-31 Mar, 01 Oct-22 Dec</td><td>1075</td></tr><tr><td>Easter 26 Mar-29 Mar</td><td>1140</td></tr><tr><td>01 Apr-31 May</td><td>1030</td></tr><tr><td>01 Jun-30 Sep</td><td>1130</td></tr></tbody></table>""",
    },
    {
        "title": "3 DAYS TAITA HILLS SAFARI RESORT & SPA MADARAKA EXPRESS PACKAGE - 2027",
        "slug": "3-days-taita-hills-safari-resort-spa-madaraka-express-package-2027",
        "duration": "3 Days / 2 Nights",
        "location": "Taita Hills Wildlife Sanctuary",
        "description": "<p>A three-day Madaraka Express safari to Taita Hills Safari Resort & Spa with game drives, waterhole viewing, World War I history, and a wildlife education visit.</p>",
        "image_url": "https://images.unsplash.com/photo-1549366021-9f761d040a94?auto=format&fit=crop&w=1800&q=80",
        "price": Decimal("630.00"),
        "start_date": date(2027, 1, 2),
        "end_date": date(2028, 1, 1),
        "starting_price_note": "Starting from USD 630 per person sharing in a double room.",
        "hotels": [("Taita Hills Safari Resort & Spa", 2, True)],
        "inclusions": "\n".join([
            "Two nights full-board accommodation",
            "Accommodation including all-day drinking water",
            "Return first-class train tickets",
            "Shared return transfers from Voi",
            "Shared game drives",
            "Sanctuary entry fees",
            "World War I talk and visit to the artifacts museum",
            "Visit to Taita Hills Wildlife Education Centre",
        ]),
        "exclusions": "\n".join([
            "Tips",
            "Laundry",
            "Beverages",
            "Items of a personal nature",
            "Any other extras not detailed",
        ]),
        "itinerary": [
            (1, "Nairobi - Taita Hills Safari Resort & Spa", "Take the morning train to Voi, transfer to the resort, have lunch, visit the artifacts museum, and enjoy an afternoon game drive."),
            (2, "Full day at Taita Hills Safari Resort & Spa", "Enjoy an early morning game drive, view wildlife at the waterhole through the tunnel, and visit Taita Hills Wildlife Education Centre."),
            (3, "Taita Hills Safari Resort & Spa - Nairobi", "Take an early morning game drive, check out after breakfast, transfer to the station, and return to Nairobi by train."),
        ],
        "pricing_table_html": """<table><thead><tr><th>Season</th><th>Single</th><th>Double</th><th>Triple</th></tr></thead><tbody><tr><td>02 Jan-31 Mar, 01 Jul-01 Jan 2028</td><td>750</td><td>630</td><td>525</td></tr><tr><td>01 Apr-30 Jun</td><td>575</td><td>575</td><td>490</td></tr></tbody></table>""",
    },
    {
        "title": "3 DAYS OL PEJETA SAFARI ESCAPE - 2027",
        "slug": "3-days-ol-pejeta-safari-escape-2027",
        "duration": "3 Days / 2 Nights",
        "location": "Ol Pejeta Conservancy, Nanyuki",
        "description": "<p>A three-day Ol Pejeta Conservancy escape from Nairobi via the Equator, with full-day game viewing, the Sweetwaters Chimpanzee Sanctuary, and northern white rhino conservation experiences.</p>",
        "image_url": "https://images.unsplash.com/photo-1523805009345-7448845a9e53?auto=format&fit=crop&w=1800&q=80",
        "price": Decimal("740.00"),
        "start_date": date(2027, 1, 1),
        "end_date": date(2027, 12, 31),
        "starting_price_note": "Starting from USD 740 per person sharing in a double room, tour van option.",
        "hotels": [("Sweetwaters Maisha Camp", 2, True), ("Sweetwaters Serena Camp", 2, False)],
        "inclusions": "\n".join([
            "Transport in a pop-up roof 4x4 Land Cruiser ideal for game viewing and photography",
            "Full-board accommodation while on safari",
            "Accommodation in a double room",
            "All conservancy entrance fees",
            "English-speaking professional driver guide",
            "All game drives as detailed in the itinerary",
            "Bottled water while on safari",
            "Personalized service",
        ]),
        "exclusions": "\n".join([
            "Tips",
            "Laundry",
            "Beverages",
            "Visas",
            "International flights",
            "Items of a personal nature",
            "Easter and festive season rates",
            "Any other extras not detailed",
        ]),
        "itinerary": [
            (1, "Nairobi - Ol Pejeta Conservancy", "Meet at the agreed pick-up point, drive to Nanyuki with an Equator crossing stop, and enjoy an afternoon or evening game drive at the conservancy."),
            (2, "Full day at Ol Pejeta Conservancy", "Enjoy a full-day game drive, visit the Sweetwaters Chimpanzee Sanctuary, stop at the hippo pool for a picnic lunch, and view the northern white rhinos."),
            (3, "Ol Pejeta Conservancy - Nairobi", "Check out after breakfast and drive back to Nairobi for an airport transfer or drop-off at the agreed point."),
        ],
        "pricing_table_html": """<h4>Tour Van Option</h4><table><thead><tr><th>Hotel option</th><th>Validity</th><th>1 pax</th><th>2 pax</th><th>4 pax</th><th>6 pax</th></tr></thead><tbody><tr><td>Sweetwaters Maisha Camp</td><td>04 Jan-28 Feb, 01 Oct-31 Oct</td><td>1245</td><td>830</td><td>705</td><td>665</td></tr><tr><td>Sweetwaters Maisha Camp</td><td>01 Mar-31 Mar</td><td>1170</td><td>775</td><td>650</td><td>610</td></tr><tr><td>Sweetwaters Maisha Camp</td><td>01 Apr-31 May</td><td>1100</td><td>740</td><td>635</td><td>600</td></tr><tr><td>Sweetwaters Serena Camp</td><td>02 Jan-28 Feb, 01 Oct-31 Oct</td><td>1250</td><td>830</td><td>710</td><td>670</td></tr><tr><td>Sweetwaters Serena Camp</td><td>01 Mar-31 Mar</td><td>1165</td><td>775</td><td>655</td><td>615</td></tr><tr><td>Sweetwaters Serena Camp</td><td>01 Apr-31 May</td><td>1100</td><td>745</td><td>640</td><td>605</td></tr></tbody></table><h4>Land Cruiser Option</h4><table><thead><tr><th>Hotel option</th><th>Validity</th><th>1 pax</th><th>2 pax</th><th>4 pax</th><th>6 pax</th></tr></thead><tbody><tr><td>Sweetwaters Serena Camp</td><td>04 Jan-28 Feb, 01 Oct-31 Oct</td><td>1565</td><td>990</td><td>785</td><td>720</td></tr><tr><td>Sweetwaters Maisha Camp</td><td>02 Jan-28 Feb, 01 Oct-31 Oct</td><td>1575</td><td>995</td><td>790</td><td>725</td></tr><tr><td>Sweetwaters Maisha Camp</td><td>01 Mar-31 Mar</td><td>1490</td><td>940</td><td>735</td><td>670</td></tr><tr><td>Sweetwaters Serena Camp</td><td>01 Apr-31 May</td><td>1425</td><td>905</td><td>720</td><td>660</td></tr></tbody></table>""",
    },
]


def add_2027_packages(apps, schema_editor):
    Destination = apps.get_model("adminside", "Destination")
    Hotel = apps.get_model("adminside", "Hotel")
    Package = apps.get_model("adminside", "Package")
    PackageFeature = apps.get_model("adminside", "PackageFeature")
    PackageItineraryDay = apps.get_model("adminside", "PackageItineraryDay")
    PackageHotelOption = apps.get_model("adminside", "PackageHotelOption")
    PackageMarketPrice = apps.get_model("adminside", "PackageMarketPrice")

    destination, _ = Destination.objects.get_or_create(
        slug="kenya",
        defaults={"name": "Kenya", "active": True, "sort_order": 1},
    )

    hotel_defaults = {
        "Salt Lick Safari Lodge": ("salt-lick-safari-lodge", "Taita Hills", ["Full board", "Waterhole viewing"]),
        "Kilaguni Serena Safari Lodge": ("kilaguni-serena-safari-lodge", "Tsavo West", ["Full board", "Safari access"]),
        "Amboseli Serena Safari Lodge": ("amboseli-serena-safari-lodge", "Amboseli", ["Full board", "Safari access"]),
        "Taita Hills Safari Resort & Spa": ("taita-hills-safari-resort-spa", "Taita Hills", ["Full board", "Waterhole viewing"]),
        "Sweetwaters Maisha Camp": ("sweetwaters-maisha-camp", "Ol Pejeta Conservancy", ["Full board", "Safari access"]),
        "Sweetwaters Serena Camp": ("sweetwaters-serena-camp", "Ol Pejeta Conservancy", ["Full board", "Safari access"]),
    }

    for data in PACKAGES:
        package, _ = Package.objects.update_or_create(
            slug=data["slug"],
            defaults={
                "title": data["title"],
                "duration": data["duration"],
                "price": data["price"],
                "destination": destination,
                "location": data["location"],
                "category": "Safari & Holiday",
                "image_url": data["image_url"],
                "description": data["description"],
                "pricing_table_html": data["pricing_table_html"],
                "inclusions": data["inclusions"],
                "exclusions": data["exclusions"],
                "start_date": data["start_date"],
                "end_date": data["end_date"],
                "starting_price_note": data["starting_price_note"],
                "is_featured": True,
                "active": True,
            },
        )

        PackageItineraryDay.objects.filter(package=package).delete()
        for day_number, title, description in data["itinerary"]:
            PackageItineraryDay.objects.create(
                package=package,
                day_number=day_number,
                title=title,
                description=description,
                sort_order=day_number,
            )

        PackageFeature.objects.filter(package=package).delete()
        for sort_order, text in enumerate(data["inclusions"].splitlines(), start=1):
            if text.strip():
                PackageFeature.objects.create(package=package, text=text.strip()[:200], sort_order=sort_order)

        PackageMarketPrice.objects.update_or_create(
            package=package,
            market="international",
            defaults={
                "currency": "USD",
                "amount": data["price"],
                "notes": "Starting price from the 2027 package document.",
                "active": True,
                "sort_order": 1,
            },
        )

        option_ids = []
        for sort_order, (hotel_name, nights, recommended) in enumerate(data["hotels"], start=1):
            hotel_slug, location, amenities = hotel_defaults[hotel_name]
            hotel, _ = Hotel.objects.get_or_create(
                slug=hotel_slug,
                defaults={
                    "name": hotel_name,
                    "rating": 4,
                    "price_per_night": Decimal("0.00"),
                    "city": "",
                    "region": location,
                    "country": "Kenya",
                    "location": location,
                    "image_url": data["image_url"],
                    "amenities": amenities,
                    "active": True,
                },
            )
            option, _ = PackageHotelOption.objects.update_or_create(
                package=package,
                hotel=hotel,
                defaults={
                    "room_type": "Single / Double / Triple" if hotel_name in {"Salt Lick Safari Lodge", "Taita Hills Safari Resort & Spa"} else "Double room",
                    "board_basis": "FB",
                    "nights": nights,
                    "price_adjustment": Decimal("0.00"),
                    "is_recommended": recommended,
                    "sort_order": sort_order,
                    "active": True,
                    "pricing_table_html": "",
                },
            )
            option_ids.append(option.id)

        PackageHotelOption.objects.filter(package=package).exclude(id__in=option_ids).delete()


def remove_2027_packages(apps, schema_editor):
    Package = apps.get_model("adminside", "Package")
    Package.objects.filter(slug__in=[data["slug"] for data in PACKAGES]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("adminside", "0010_package_overviews"),
    ]

    operations = [
        migrations.RunPython(add_2027_packages, remove_2027_packages),
    ]
