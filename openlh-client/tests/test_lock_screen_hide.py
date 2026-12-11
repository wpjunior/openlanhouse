# Regression check: once the lock screen is hidden, the login window must stay hidden.
# Needs an X display (CI runs it under Xvfb): python test_lock_screen_hide.py
import sys, gtk, gobject
from OpenlhClient.ui.background import X11LockScreenWindow

child = gtk.Window(gtk.WINDOW_TOPLEVEL)
child.add(gtk.Entry())
child.show_all()
bg = X11LockScreenWindow()
bg.show()
bg.set_child_window(child)
gobject.timeout_add(2000, bg.hide)
gobject.timeout_add(5000, gtk.main_quit)  # long enough for GRAB_BROKEN and the 1s grab retries
gtk.main()
assert not (child.flags() & gtk.VISIBLE), "login window came back after the lock screen was hidden"
print "ok"
