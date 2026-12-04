import src.gui.gui as gui
import src.logging.logging as lg
import src.settings.settings as st

from typing import Any

logger = lg.logger

readHandler = st.Read()
writeHandler = st.Write()

settings = {}

if __name__ == "__main__":
    logger.info(f"Logging started: {logger=}")

    logger.info("Reading settings file")
    file = readHandler.read()
    logger.debug(f"{file=}")

    if not file: # sets defaults
        logger.debug("Settings file empty, generating defaults")
        writeHandler.setDefaults()

    if file:
        settings: dict[str, Any] = readHandler.read()

        gui.App.font_family =   settings['font']['font-family']
        gui.App.font_size   =   settings['font']['font-size']
        gui.App.theme       =   settings['theme']

        gui.App.useScreenDimsForWH  = settings['useScreenDimsForWH']
        gui.App.dims        = settings['dims']                    

    logger.debug("Starting GUI")
    gui.run()