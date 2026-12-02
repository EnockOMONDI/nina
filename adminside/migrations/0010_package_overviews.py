from django.db import migrations


PACKAGE_OVERVIEWS = {
    1: "A three-day Amboseli safari featuring game drives, elephant sightings, and views of Mount Kilimanjaro.",
    2: "A seven-day Sopa Lodges safari circuit through Amboseli, Lake Naivasha, Maasai Mara, and Lake Nakuru, with game drives throughout.",
    3: "A six-day Sopa Lodges safari combining Amboseli, Lake Naivasha, and Maasai Mara with game drives and optional cultural and boat experiences.",
    4: "A two-night escape to Lake Elementaita, offering a peaceful Great Rift Valley setting known for scenic views and wildlife.",
    6: "A three-day Maasai Mara safari with a Great Rift Valley viewpoint stop, game drives, and optional balloon or nature experiences.",
    7: "A three-day Madaraka Express journey to Salt Lick Safari Lodge with Taita Hills game drives, World War I history, and conservation experiences.",
    8: "A three-day Samburu safari with an Equator stop and game drives in search of the reserve's distinctive wildlife.",
    9: "A train-linked safari through Tsavo West and Amboseli with game drives, a nature walk, and a bush barbecue experience.",
    10: "A three-day Madaraka Express safari to Taita Hills Safari Resort with game drives, waterhole viewing, and a wildlife education visit.",
    11: "A three-night South Coast stay focused on beach relaxation, marine life, biodiversity, and local coastal culture.",
    12: "A three-day Ol Pejeta Conservancy escape from Nairobi via Nanyuki and the Equator, with time for wildlife viewing and conservation experiences.",
    13: "A three-night North Coast stay designed for a relaxed Kenyan coastal break and time by the beach.",
    14: "A three-night North Coast holiday combining beach relaxation with opportunities for coastal culture, history, and local activities.",
    15: "A three-night South Coast stay focused on beach relaxation, marine life, biodiversity, and local coastal culture.",
    16: "A six-day train-linked journey combining Amboseli and Tsavo West safaris with a Mombasa beach stay, game drives, and a nature walk.",
    17: "A six-day Sopa Lodges safari through Amboseli, Lake Naivasha, and Maasai Mara with scenic transfers and extended game drives.",
    18: "A seven-day Sopa Lodges safari covering Amboseli, Lake Naivasha, Maasai Mara, and Lake Nakuru with game drives across Kenya's Rift Valley landscapes.",
    19: "A beach stay at Baobab Beach Resort in Diani, set along Kenya's South Coast with white sand, warm coastal weather, and marine life nearby.",
}


def set_package_overviews(apps, schema_editor):
    Package = apps.get_model("adminside", "Package")
    for package_id, overview in PACKAGE_OVERVIEWS.items():
        Package.objects.filter(pk=package_id).update(description=f"<p>{overview}</p>")


def restore_package_overviews(apps, schema_editor):
    # The previous rich descriptions are intentionally not restored automatically.
    # The migration is forward-focused and the old content remains in git history.
    pass


class Migration(migrations.Migration):
    dependencies = [
        ("adminside", "0009_hotel_city_hotel_country_hotel_region"),
    ]

    operations = [
        migrations.RunPython(set_package_overviews, restore_package_overviews),
    ]
