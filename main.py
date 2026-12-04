import src.gui.gui as gui
import src.logging.logging as lg

logger = lg.logger

if __name__ == "__main__":
    logger.info(f"Logging started: {logger=}")

    logger.debug("Starting GUI")
    gui.run()