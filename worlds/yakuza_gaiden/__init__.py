<<<<<<< HEAD
from worlds.LauncherComponents import Component, Type, components, icon_paths, launch as launch_component

from .output import generate_output
from .world import YakuzaGaiden as YakuzaGaiden
from .settings import YakuzaGaidenSettings


def launch_client(*args):
    from .Client import launch
    launch_component(launch, name="YakuzaGaidenClient", args=args)

icon_paths['yakuza_gaiden_icon'] = f"ap:{__name__}/Assets/icon.png"

components.append(
    Component(
        "Yakuza Gaiden Client",
        func=launch_client,
        component_type=Type.CLIENT,
        icon='yakuza_gaiden_icon',
        game_name="Yakuza Gaiden",
        supports_uri=True,
    )
)
=======
# The first thing you should make for your world is an archipelago.json manifest file.
# You can reference APQuest's, but you should change the "game" field (obviously),
# and you should also change the "minimum_ap_version" - probably to the current value of Utils.__version__.

# Apart from the regular apworld code that allows generating multiworld seeds with your game,
# your apworld might have other "components" that should be launchable from the Archipelago Launcher.
# You can ignore this for now. If you are specifically interested in components, you can read components.py.
from . import components as components
from .output import generate_output
# The main thing we do in our __init__.py is importing our world class from our world.py to initialize it.
# Obviously, this world class needs to exist first. For this, read world.py.
from .world import YakuzaGaiden as YakuzaGaiden
>>>>>>> da8f9059 (first ap implementation for yak gaiden)
