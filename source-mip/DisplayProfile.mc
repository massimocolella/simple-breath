using Toybox.Graphics as Gfx;

// Memory-in-pixel watches keep the system fonts, which stay sharp on displays
// with few colors.
module DisplayProfile {
    const IS_AMOLED = false;

    function loadTitleFont() {
        return Gfx.FONT_SMALL;
    }

    function loadNumberFont() {
        return Gfx.FONT_SMALL;
    }

    function loadSmallFont() {
        return Gfx.FONT_XTINY;
    }
}
