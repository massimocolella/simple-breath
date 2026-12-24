using Toybox.WatchUi as Ui;

class RespiroDelegate extends Ui.BehaviorDelegate {
    private var _view;

    function initialize(view) {
        BehaviorDelegate.initialize();
        _view = view;
    }

    // On touch watches Select is triggered by both START and a screen tap.
    // Declining it lets onKey and onTap tell the two apart.
    function onSelect() {
        return false;
    }

    function onKey(keyEvent) {
        if (keyEvent.getKey() == Ui.KEY_ENTER) {
            _view.toggle();
            return true;
        }

        return false;
    }

    function onTap(clickEvent) {
        // An accidental touch must not interrupt a running session.
        if (!_view.isRunning()) {
            _view.start();
        }

        return true;
    }

    function onMenu() {
        if (_view.isRunning()) {
            return true;
        }

        var configuredMinutes = _view.getSessionDurationMinutes();
        var focus = 0;

        if (configuredMinutes == 5) {
            focus = 1;
        } else if (configuredMinutes == 10) {
            focus = 2;
        } else if (configuredMinutes == 15) {
            focus = 3;
        } else if (configuredMinutes == 20) {
            focus = 4;
        }

        var menu = new Ui.Menu2({
            :title => Rez.Strings.SessionDurationTitle
        });
        menu.addItem(new Ui.MenuItem(
            Rez.Strings.SessionUnlimited,
            null,
            0,
            null
        ));
        menu.addItem(new Ui.MenuItem(
            Rez.Strings.Session5Minutes,
            null,
            5,
            null
        ));
        menu.addItem(new Ui.MenuItem(
            Rez.Strings.Session10Minutes,
            null,
            10,
            null
        ));
        menu.addItem(new Ui.MenuItem(
            Rez.Strings.Session15Minutes,
            null,
            15,
            null
        ));
        menu.addItem(new Ui.MenuItem(
            Rez.Strings.Session20Minutes,
            null,
            20,
            null
        ));

        // Focusing an item scrolls it to the top edge. Round AMOLED displays cut
        // it off there together with the title, so their menu opens unscrolled.
        if (focus > 0 && !DisplayProfile.IS_AMOLED) {
            menu.setFocus(focus);
        }

        Ui.pushView(
            menu,
            new RespiroSessionDurationMenuDelegate(_view),
            Ui.SLIDE_UP
        );
        return true;
    }

    function onNextPage() {
        return onMenu();
    }

    function onBack() {
        if (_view.isRunning()) {
            _view.stop();
            return true;
        }

        return false;
    }
}
