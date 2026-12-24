using Toybox.WatchUi as Ui;

module DisplayProfile {
    const IS_AMOLED = true;

    function loadTitleFont() {
        return Ui.loadResource(Rez.Fonts.Title);
    }

    function loadNumberFont() {
        return Ui.loadResource(Rez.Fonts.Number);
    }

    function loadSmallFont() {
        return Ui.loadResource(Rez.Fonts.Small);
    }
}
