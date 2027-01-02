# Changelog

## 1.6.0

Dash 1.6 is stable. Everything the 1.6 betas and release candidates added is here for everyone.

### New Features

- GlassHome now speaks French, Spanish and German, from the first setup screen to every GlassHome widget. Each person in your home picks their own language, and dates, times and temperatures are written the way their country writes them.
- A theme can bring snow that falls past your widgets and settles on top of them, light, steady or heavy: pick it at the bottom of the theme studio's Background tab.
- On a computer, turn the scroll wheel over a light to dim or brighten it, and over a thermostat, fan or speaker to turn it up or down. Settings > General can make it wait for Shift.
- A theme unlocked by a card on glasshome.app applies from the theme browser without Pro and brings its own photo.
- What's new walks you through 1.6 in seven pictures.

### Improvements

- Scrolling on wall tablets is about three times smoother, close to 60 frames a second, and a widget's sheet opens about twice as smoothly.
- Each widget's glass takes one colour: Area is warm, Light follows the bulb, the Electricity grid follows its band and Energy balance reads dark at night. Frosted glass now looks clearly frosted, and the studio's Grain setting is called Frost.
- Widget settings are simpler: options most homes never change sit under More settings, a few short choices show as buttons, a pick-several choice is a grid of checkboxes, and a setting that needs fixing says what is wrong right under it.
- A widget that is not set up shows its icon, its name and "Tap to set up", and tapping or holding it opens its settings. A widget you have not named shows its room or its device's name.
- When you add a widget and only one device in your home fits, that device is already picked.
- A widget's sheet can open a second page, and Back returns you to where you were. Holding one device in a group of covers or fans narrows the controls to it, and holding a group of buttons lists each button with when it was last pressed.
- A widget now has to ask by name before it can read a phone's address, notifications or network details. The permission screen lists the most private ones first, in plain words, and nothing is granted until you press Allow there.
- The Glass House wallpaper is repainted sharper by day and by night, and it takes the place of the retired Geometric Houses wallpaper.
- Widgets built for the new widget kit run beside the widgets you already have, so community widgets can move to it without breaking your boards.
- Notifications stay on screen longer, and errors and Undo prompts stay longest.
- In the Android app, Change server also sits on the sign-in, setup and error screens.

### Bug Fixes

- Reloading your dashboard often, or from several tablets that reach GlassHome through one address, no longer leaves the board blank for a minute.
- Settings > Home Assistant has no Disconnect button anymore, because it could leave everyone unable to sign in. To move to a new Home Assistant address, type it, press Save and sign in there once: GlassHome keeps the new address only after that sign-in works.
- When GlassHome refuses a sign-in made through a different Home Assistant address, it names the address to use and fills it in for you.
- A dashboard with many Sensor widgets draws every history graph, and two widgets charting one sensor over different spans each show their full span.
- A change the server never answers shows a failure message after 30 seconds, where its button could stay on Saving forever.
- Household members no longer see Install, Update and Remove for widgets, which only an admin can use.
- A widget you update by hand while an automatic update starts keeps your version, and rolling a widget back restores that version's settings.
- A widget's state, such as Unlocked or Open, shows in your language as soon as the board loads.
- After too many wrong tries, signing in with a name and password says to wait a few minutes.

## 1.6.0-rc.3

### Improvements

- A theme unlocked by a card on glasshome.app now shows in the theme browser only for homes holding the card, and brings its own photo when you apply it. The Glass House in Snow wallpaper moved into that theme, so a home that picked it as a built-in background sees the Glass House again.
- Snow now settles along the top of each widget and piles up in its corner.
- Frosted glass now looks clearly frosted, milkier and calmer than Glass, and the studio's Grain setting is now called Frost, which sets how milky the glass gets.
- What's new walks you through 1.6 in seven pictures: your own language, snow, scroll to dim, coloured glass, simpler settings and smoother tablets.

### Bug Fixes

- Falling snow keeps coming back when you return to the tab, instead of falling once after the page loads and then stopping for good.

## 1.6.0-rc.2

### Bug Fixes

- People you invite no longer see What's new on their first visit.
- When GlassHome has paused sharing, sharing a theme or dashboard now says sharing is paused for now, instead of saying GlassHome can't be reached.
- Household members no longer see Install, Update and Remove buttons for widgets, which only an admin can use.
- After too many wrong tries, signing in with a name and password says to wait a few minutes instead of saying the password is wrong.
- Sharing a theme or dashboard that GlassHome refuses, such as a suspended item or a name your account can't share under, now says why.
- In the iPhone app, locked widgets and Pro-only errors now say they need GlassHome Pro, with no upgrade offer.
- Reloading your dashboard often, or from several tablets that reach GlassHome through one address, no longer leaves the board blank for a minute.
- When connecting your GlassHome account fails because the computer GlassHome runs on can't reach glasshome.app, the message now says so, and the server log names the cause.
- A dashboard with many Sensor widgets now draws every history graph, where some used to stay empty.
- An icon that failed to load once loads again on the next try, instead of staying blank until you reload.
- In a test demo, picking a photo for a widget says once that the demo can't do that.

## 1.6.0-rc.1

### Improvements

- Scrolling your dashboard on wall tablets is about three times smoother and reaches close to 60 frames a second, because the frosted glass behind your widgets clears while things move and frosts again once they stop.
- A widget's sheet opens about twice as smoothly on tablets, and a room's sheet shows up a quarter second sooner.
- The Glass House wallpaper is repainted sharper, by day and by night, with the house's rooms, lamps and reflections matching between the two.
- Widget settings keep the options most homes never change under More settings, which opens as one panel and names what it holds.
- In a widget's settings, a choice between a few short words shows them all as buttons, a pick-several choice is a grid of checkboxes, and a yes-or-no setting sits on one line with its switch.
- When you add a widget that needs a device and your home has only one that fits, that device is already picked.
- When you add a widget, a setting that needs fixing says what is wrong right under it.
- The icon picker names the icon you picked in words.
- The invite page greets you with one heading, "You're invited to" and your home's name.

### Bug Fixes

- A number you leave empty in a widget's settings stays empty and shows its usual value as a hint.
- The line under a window's title uses the room beside the close button, so a short line no longer wraps.
- Titles and descriptions break into even lines, so one word no longer sits alone on the last line.
- The last row of widgets now stops a little above the dock, where it touched the dock's edge.
- Naming a widget right after you save its settings no longer closes the Name window while you type.

## 1.6.0-beta.2

### New Features

- A theme can now bring snow that falls past your widgets and leaves a little frost in their corners: pick it at the bottom of the theme studio's Background tab, light, steady or heavy, and the Glass House in Snow wallpaper joins the built-in backgrounds.
- A theme unlocked by a card on glasshome.app now applies from the theme browser without Pro.

### Improvements

- The Geometric Houses wallpaper is retired: homes and themes that used it now show the Glass House wallpaper, and the sign-in and setup screens show it too.
- In edit mode you can rename a widget once the widget's author has moved it to the new widget kit, and until then it keeps its Title setting.
- A widget you have not named shows its room, a device's name or what it is, such as Light, so the Weather widget now shows your weather device's name.
- Notifications stay on screen longer, and errors and Undo prompts stay longest, so you have time to read them.
- Widgets built for the new widget kit install and run beside the widgets you already have, so community widgets can update to it without breaking your boards.
- Signing out a person's device or deleting a photo now shows on screen at once, without waiting for the server.
- When your shares or a shared dashboard fail to load, a Try again button now appears.
- A widget's settings show its icon beside its name, the same as every other dialog.
- Holding a widget that has nothing more to show now opens its settings, where it used to shake, and the settings list what is wrong when two of them do not fit together.
- A widget that is not set up yet now says "Tap to set up", and tapping it opens its settings, the same as holding it.
- A widget that is not set up now shows its icon and name where it used to say "No light entity" and the like.
- Holding one device in a group of covers or fans now narrows the controls to that device, the way it already did for lights.
- A widget's sheet can now open a second page over the first, and Back at the top returns you to where you were, the same way Back returns you from one device to the whole group.
- Holding a group of buttons now lists each button and when it was last pressed, where it used to open settings.
- Each widget's glass now takes one colour: Area is always warm, Light follows the bulb's colour, the Electricity grid follows its band, and Energy balance reads dark at night. Weather's sheet shows the sky, and every widget's sheet shows its widget's icon.
- A pick-one control with more than 6 choices, such as a light's effects or a speaker's sources, now opens as a list.
- A light's effects, a speaker's sources and sound modes, and a fan's air flow now use the same segmented control as the rest of the widget.
- Open and Close on a cover, and previous and next on a media player, now show a check mark for a moment once they have run.
- In a widget's sheet, a speaker's Shuffle and a fan's Oscillate are now switches, and a light's colour presets stay in one row of swatches however many you have.
- Tapping plus or minus on a thermostat now changes its target at once.
- A switch in a widget's settings now says Off and On beside it, where it said Disabled and Enabled.
- A widget now has to ask for a phone's address, notifications or network details by name before it can read them, and the permission screen lists these, your zones, cameras, locks and where people are first, in plain words.
- Allow on a widget that is waiting for permission now opens the full list of what it asks for, and nothing is granted until you allow it there.
- A widget can no longer draw over the permission screen, other GlassHome dialogs or messages, and GlassHome's messages about a widget only name your own devices, never words the widget chose.

### Bug Fixes

- Settings > Home Assistant no longer has a Disconnect button, because disconnecting could leave everyone in your home unable to sign in again; to move GlassHome to a new Home Assistant address, type it in the same box and press Save, then sign in to Home Assistant there once, and GlassHome keeps the new address only after that sign-in works.
- An automatic widget update that starts while you update the same widget by hand now leaves your version in place, where it could install an older one over it.
- Rolling a widget back while it updates now restores the settings of the version it returns to, where it could bring back settings from an older version.
- Opening a sheet or dialog with the keyboard now puts focus on the option that is picked, such as a thermostat's current mode, where it used to land on the first one.
- When setup cannot reach the server, it now shows the ways to sign in, where it used to show an empty page.
- Pressing Retry on the "Can't reach the server" screen keeps the screen up and shows Connecting..., where it used to flash a blank page.
- Searching for an icon no longer shows results for an earlier search when the answers arrive out of order.
- A change the server never answers now shows a failure message after 30 seconds, where its button could stay on Saving forever.
- With a keyboard, Tab now stays inside a widget's settings after you have opened that widget's controls, where it could leave the dialog after Save.
- Two widgets charting the same sensor over different time spans now each show their full span.
- If your home ever loses its Home Assistant address and nobody can sign in, set it in the app's Configuration tab (or HA_URL in Docker) and restart GlassHome; it fills in a missing address and never replaces a saved one.
- When GlassHome refuses a sign-in because you used a different Home Assistant address than the one it is set to, it now names the address to use, and the sign-in screen fills that address in for you.
- A widget's state, such as Unlocked or Open, now shows in your language as soon as the board loads, where the word could change a moment later.
- Settings now shows People & Devices once your people and devices have loaded, where it could say "No devices yet" for a moment and push the sections below it down.

## 1.6.0-beta.1

### New Features

- GlassHome now speaks French, Spanish and German, from the first setup screen to every GlassHome widget, and each person in your home picks their own language, with dates, times and temperatures written the way their country writes them.
- On a computer, turn the scroll wheel over a light to dim or brighten it, and over the thermostat, a fan or a speaker to turn it up or down. If you would rather hold Shift for that, Settings > General has a switch.

### Improvements

- In the Android app, Change server now also sits on the sign-in, setup and error screens, so you can move to another GlassHome without signing in first.

## 1.5.1

### Bug Fixes

- A sensor with a very long history no longer stops your GlassHome widgets, and a widget that is waiting to start again now says so, so the dashboard never shows blank slots.

## 1.5.0

Dash 1.5 is stable. Everything the 1.5 betas and release candidates added is here for everyone.

### New Features

- GlassHome now has an Android app: type your Dash address once, and away from home it switches to your remote address by itself. On a wall tablet it can be the Home app, so it opens by itself when the tablet starts, and it recovers on its own if its page freezes.
- Your dashboards now live in a dock. Everyone starts with every dashboard they can see, in the order the home chose, and on a tablet or computer the dock can sit on the left or right edge.
- The dock's + slot adds a dashboard from a layout and a room you pick, with a face for each person who sees it.
- Swipe sideways with one or two fingers, or two fingers on a trackpad, to move to the next or previous dashboard in your dock.
- Every widget now runs sealed, kept apart from your dashboard and your sign-in, and Settings tells you when one was stopped and why.
- A shared tablet can sleep when nobody touches it and wake when someone walks in, with a clock, a dimmed dashboard or a black screen in between.
- Cameras show a speaker button for cameras with a microphone, and holding a camera opens it big and full screen.

### Improvements

- Dashboards open faster and widgets appear sooner, most of all on iPhones and wall tablets, and scrolling stutters less.
- While editing, the layout picker, Add widget and Done sit together in one bar beside the dock.
- Every dialog opens with an icon or picture, a short title and one line, with its buttons together at the bottom right.
- Blur in Settings is a simple on or off switch.
- Copy diagnostics shows which widget kept the page busy and when.

### Bug Fixes

- When one widget works your dashboard too hard, only that widget stops and says so, and the widgets beside it keep running.
- When a change cannot be saved, such as moving a widget, you now see a message saying so.
- A dashboard left open for days stays signed in.
- On a slow connection, the dashboard keeps every device change while it catches up.
- Menus, pickers and dropdowns inside a widget open right under the button you tapped.
- Screen readers name more buttons, switches and fields across Settings and the widget library.

## 1.5.0-rc.7

### Bug Fixes

- Menus, pickers and dropdowns inside a widget open right under the button you tapped, where they could land off to one side.
- Sections that fold open inside a widget, such as an accordion, now open and close smoothly instead of jumping halfway.
- When a change cannot be saved, such as moving a widget, you now see a message saying so, where the widget used to snap back with no explanation.
- After you set up a new home, you are no longer greeted with What's new for the version you just installed.

## 1.5.0-rc.6

### Improvements

- Widgets now run off the main thread by default, so the dashboard answers touches while they load and an iPhone shows every widget in about half the time.
- Widgets appear sooner when a board opens, most of all on iPhones.

### Bug Fixes

- On a phone with a notch, notifications now appear below it instead of under it.
- A dashboard left open for days stays signed in, where it could sign out when its sign-in cookie ran out.
- A widget you roll back to an earlier version stays there until a newer release comes out, where it could update itself again overnight.
- Without Pro, community widgets you installed keep working but no longer update on their own, matching the Update button, which already asked for Pro.
- Without Pro, a community widget's Update button shows the Pro lock, where it offered an update that would not install.

## 1.5.0-rc.5

### Improvements

- Changing a thermostat's mode on an iPhone or iPad answers at once, where it used to freeze the dashboard for a moment.
- On a wall tablet, a flood of updates from Home Assistant, such as when many sensors report together, no longer makes touches wait for seconds.
- After Home Assistant restarts or the app reconnects, widgets no longer all redraw when nothing changed, and calendars and forecasts that failed to load come back on their own.

### Bug Fixes

- On a slow connection, the dashboard keeps every device change while it catches up, where it used to drop some and show a stale state until the next change.
- After you reopen the app following a few minutes in the background, widgets no longer show as stopped.
- With a screen reader, choosing a menu item with the mouse no longer reads the item and its button a second time.
- On a slider with two handles, such as a thermostat's heat and cool range, dragging the lower handle no longer moves the upper one when the two sit close together.
- On an iPhone or iPad, a widget's sheet now drags down from anywhere in its body, and holding a widget no longer selects its text.

## 1.5.0-rc.3

### Improvements

- While editing, the layout picker, Add widget and Done now sit together in one bar beside the dock, on whichever edge it is; This home or Just me for settings moves to the top of Settings.
- Every dialog now opens with an icon or picture, a short title and one line, with its buttons together at the bottom right, so you see what it is about without reading a paragraph.
- Copy diagnostics now shows which widget kept the page busy and when, so a slow or frozen dashboard can be reported without reproducing it.
- Creating a dashboard no longer needs a room or a name: the room choice is marked optional, and a dashboard with no name is called "New dashboard".
- On a wall tablet, the screen keeps up when the on-screen keyboard opens or closes, where it used to freeze for most of a second each time.
- On a wall tablet, settings sheets open and close sooner, starting or finishing editing takes less time, and swiping between dashboards stutters less.
- On a wall tablet, the first touch after the screen has been still answers sooner, and the dashboard no longer hitches when its animations pause.
- On a wall tablet, the dashboard behind an open settings sheet is dimmed instead of blurred, so the sheet moves a little more smoothly.
- On a wall tablet, a widget's settings and dialogs open and animate more smoothly on a dashboard with many widgets.
- Animated widgets such as the weather hold still while a settings sheet or dialog is open, so it moves smoothly on a wall tablet.
- On a tablet or wide screen, holding a widget you opened a moment ago shows its sheet right away instead of building it again.
- Menus, dropdown lists and dialogs now open in one smooth motion with all their rows at once, so they open without stutter on a wall tablet.
- Widgets now arrive together when a dashboard opens, and the "One by one" setting is gone.
- On an iPhone or iPad that opens GlassHome at a plain http address, the dashboard loads much sooner and widgets appear a few at a time instead of after one long freeze.
- Settings has a new experimental switch that runs widgets off the main thread, so the dashboard stays responsive while widgets load; some widget controls may not work with it on yet.
- Dash now downloads the widget engine at a sixth of its old size, so a first load on a slow connection finishes sooner, and an iPhone or iPad no longer pauses while it arrives.
- The Abstract Pattern wallpaper's waves move more smoothly on a wall tablet and keep the tablet less busy.

### Bug Fixes

- With reduced motion turned on in your device settings, sheets, switches and cards change at once instead of still fading or sliding.
- Menus, dropdown lists, color pickers and sliders inside widgets now open in the right place and respond to taps, drags and keys.
- Connecting your Hub account no longer says it belongs to "another user" when that user is you: Dash asks whether both profiles are you and keeps one with your dashboards, and signing in with Home Assistant from the banner keeps you on your own profile.
- Dash now calls your glasshome.app account your Hub account everywhere, and tapping the words explains what it is.
- Holding a widget that has nothing more to show now gives it a small shake, instead of a note that could appear in a corner of the screen.
- On a wide screen, notifications now sit just above the dock, however tall it is, instead of at a fixed height that could touch it.
- Copy diagnostics no longer includes your Home Assistant address or anything a widget wrote, so the report is safe to paste in a public channel.
- Lights that only switch on and off, like a Shelly relay, now show 100% when on instead of 0%.
- With reduced motion turned on, lists and menus show every row at once instead of one after another.
- On a phone, a widget's sheet now follows your finger from anywhere on it, instead of only from the small bar at its top, and its rounded corners no longer show a grey ring.
- A tab under your finger or pointer stays easy to read in both light and dark themes.
- Screen readers now say when something is loading, and read icons that carry their own label.
- In a long dropdown list, the choice you move to with the keyboard now scrolls into view.
- In light mode, the area widget's room photo now shows clearly under a soft dark shade instead of a milky white fade.
- On an older iPad (iPadOS 16 or 17), buttons no longer shrink to a sliver under your finger, so the release candidate notice closes with one tap.
- When a dashboard opens, the dock's page dots are in place from the start instead of appearing a moment later and nudging the dock, and a dock whose dashboards fill its pages exactly no longer shows an extra empty dot.

## 1.5.0-rc.2

### Bug Fixes

- Changing a thermostat's mode or preset no longer pauses your GlassHome widgets after a few seconds. Rows of choices, like a thermostat's modes, also stop working in the background while they are on screen.
- Leaving Dash for another page no longer sometimes reloads Dash instead.

## 1.5.0-rc.1

### New Features

- Everyone now starts with every dashboard they can see in their dock, in the order the home chose, and the dock can sit on the left or right edge of a tablet or computer.
- The dock's + slot adds a dashboard from a layout you pick, for a room you pick, and a face for each person who sees it; More opens the full layout browser.

### Improvements

- Swipe sideways with one or two fingers, or two fingers on a trackpad, to move to the next or previous dashboard in your dock. Dragging a widget's slider still just moves the slider.
- Widgets now show up in place when a dashboard opens, which keeps opening smooth on tablets; you can turn an entrance back on in Settings > Grid.
- Beta and release candidate builds can hide the corner ribbon with a switch in Settings > General.
- Blur in Settings is now a simple on or off switch, on by default, and scrolling is smoother on tablets and phones; turn it off on a slow device.
- Widgets from different publishers now run apart, so one widget can no longer change another's settings or turn it off.
- A row of choices that runs out of room, like a thermostat's modes, now wraps into even rows instead of leaving one choice alone on a line.
- Screen readers now hear a widget that is still loading as busy, and read it once it has drawn.
- A widget's settings open with the cursor in their first text field, and Tab and Shift+Tab wrap through every field and button in the sheet.
- A widget's settings open and keep up with your typing faster on slower tablets.
- While the screen sleeps black or shows the clock, widgets rest too and catch up the moment you wake it, so a wall tablet does less work overnight; a dimmed screen keeps them live.
- The light and area widgets remember the colours you picked last, for each person, even after a reload.

### Bug Fixes

- Widgets on slower tablets no longer get turned off just for running slowly; a widget is stopped only when it does far too much work.
- When one widget works your dashboard too hard, only that widget stops and says so, and the widgets beside it keep running.
- A widget's settings let you upload a photo of your own, or pick one you uploaded before, and the widget shows it on your dashboard. Delete photos in Settings > Media.
- With Pro, saving a theme, adding a shared dashboard or publishing right after opening no longer asks you to get Pro.
- Thermostats, water heaters, humidifiers and valves listed in a widget's sheet can be set by sliding their row, in the device's own steps, and a device the widget may only read no longer looks like a button you can press.
- A widget's sheet you open by holding it on a phone now takes keyboard focus, so Escape closes it.
- Camera widgets play live video again and open full screen, and calendar widgets show their events again.
- A stopped widget and a widget's setup show the widget's name instead of its short code name.
- A widget asking to read sensors and on/off sensors now lists them as two lines instead of "Read your sensors" twice.

## 1.5.0-beta.7

### Bug Fixes

- Setup tells you when the address you typed answers but isn't Home Assistant, instead of sending you to a black page, and shows the Home Assistant address it will sign you in at.
- Widgets show your material's glow and shadow around their edges again, and a light that is on glows in its own colour.
- Screen readers name each material in the creator studio and the browser by its name alone, without the words of its preview.
- The climate widget shows its dark colours when your dashboard is in dark mode.

## 1.5.0-beta.6

### New Features

- The GlassHome Android app connects to your Dash: type its address once, and away from home it switches to your remote address by itself.

### Improvements

- Every widget now runs sealed, and Developer Mode no longer runs widgets inside the page.
- Beta and release candidate builds now show a ribbon in the corner and ask once before you use them.
- A widget's details say which Dash it needs, and whether that Dash is out or still in beta.
- When you change your GlassHome password, linked dashboards ask you to connect again.
- Linking a dashboard to your GlassHome account asks you to sign in again if your last sign-in was a while ago, and GlassHome emails you whenever a dashboard is linked.

### Bug Fixes

- Scrolling your dashboard stutters less on wall tablets and phones, most of all with blur set to None, which now really turns blur off in Chrome.
- Setup finds Home Assistant OS installs from 2026.8 on, which answer at `http://homeassistant.local` without a port.
- PRO bought after linking your GlassHome account shows up as soon as you open Settings.
- A sealed widget stuck in a long calculation no longer freezes your dashboard; it is stopped within a moment.
- Widgets no longer stop with "This widget stopped your dashboard" when you leave dash and come back in the same tab; a widget already showing it needs Turn back on once.
- Widgets show what changes in Home Assistant as it happens again: a light you tap reads on straight away instead of after a reload.
- With a keyboard, you can search for and pick a room in a widget's settings.
- Screen readers name the edit and delete buttons beside each dashboard and dock item in Settings, and the fields of the dashboard forms by their labels.
- Opening the demo home no longer sends you back to the start of setup when you tap Open my dashboard quickly.
- Browsers built on WebKit for Linux, such as GNOME Web and Cog kiosks, no longer freeze and crash on "Opening your dashboard" after setup.
- The dock shows a dashboard's new name and icon after you rename it or change its icon.
- Screen readers say which widget each Add, Install and Update button in the widget library is for.
- In Firefox and Safari, a name you give a theme in the creator studio sticks when you press Enter.
- Screen readers name the Safe mode and automatic update switches in Settings and in a widget's details.
- In edit mode, and on the Settings page for an admin, you can scroll the last row clear of the bar floating above the dock.

## 1.5.0-beta.5

### Bug Fixes

- The entity picker, image chooser and Save button in a widget's settings respond to clicks again.

## 1.5.0-beta.4

### Bug Fixes

- Widgets keep running when you come back to a dashboard that sat in a background tab.
- iPads on iPadOS 16 or 17 show your dashboard again instead of a black screen.
- Fields in a widget's settings no longer run into the dialog's right edge.

## 1.5.0-beta.3

### Bug Fixes

- You can type in a widget's settings again, pick its entities and save.

## 1.5.0-beta.2

### New Features

- Cameras with a microphone show a speaker button: tap it to hear the camera.
- Hold a camera to watch it big, go full screen and see its details.
- Widgets now run sealed by default, kept apart from your dashboard and your sign-in.
- Settings tells you when a sealed widget was stopped, and why.

### Improvements

- Boards you come back to open faster, because their widgets stay ready.
- The widgets on screen show first while the rest of a board loads.
- Forecasts, history graphs and energy totals show in sealed widgets.
- Settings links to GlassHome's imprint and privacy policy.

### Bug Fixes

- Edit dialogs, menus and pop-ups inside widgets open, stay open and keep focus where they should.
- On slower tablets, widgets keep running while you browse and edit your boards.
- In the app, icons show right after first-time setup.

## 1.5.0-beta.1

### New Features

- Developer mode can run widgets in a sealed space, a preview of how every widget will run, and Settings shows what each sealed widget may do and what it was refused.

## 1.4.5

### Improvements

- The highlight in menus and pickers now glides from row to row as you move the pointer.

### Bug Fixes

- Wall displays with an older built-in browser, such as the Shelly Wall Display, show your dashboard again instead of a black screen.
- With Reduce motion on, tapping a list or a menu opens it instead of choosing whatever sits under your finger.

### Security

- Wall displays and phones you connected with Quick-Connect sign in once more after this update; their sign-in now stays out of reach of every widget.

## 1.4.4

### New Features

- Admins can open the demo home from Settings to try things without touching their own home.

### Improvements

- Themes, materials and dashboards that come with GlassHome now carry the official check and a "Built in" label when you browse them.

### Bug Fixes

- Copy diagnostics and the other copy buttons work when you open GlassHome by its local address.
- The demo home you open before setup can install widgets, add dashboards and upload pictures again, and widgets you are building connect to it again.
- A demo home can no longer link a GlassHome account.
- The theme, material or dashboard you pick shows its whole outline again, even at the top of the list.

## 1.4.3

### Improvements

- GlassHome no longer stores the network address each sign-in came from, and clears the ones it kept before.

### Bug Fixes

- Once your home is set up, nobody who reaches it over remote access can start a demo home on it, and a demo tried before setup ends when you set up.
- Pictures you upload for your themes are listed only to people signed in to your home.

## 1.4.2

### Improvements

- The "This home / Just me" switch in Settings is a small single pill that takes less room above the dock.

### Bug Fixes

- Leaving the demo no longer ends another visitor's demo, and the demo has room for many more visitors at once.

## 1.4.1

### Improvements

- The What's new slideshow fills more of the screen, so its pictures are easy to read.
- The editing slide in What's new shows a clear two-finger pinch.

### Bug Fixes

- Pictures and text in dialogs sit centred again on screens whose scrollbars float over the page.

## 1.4.0

Everything from the 1.4.0 betas, rolled up for the stable channel. Since 1.3.1:

### New Features

- The creator studio opens beside your dashboard and your home wears each change as you make it: start from a theme or a photo, then pick the background, accent, glass tint, corners and material.
- Pick what your glass is made of (Glass, Frosted, Paper, Neon or Chalk) and tune every part of it in the studio's Material tab, from the light's direction to a raised or pressed-in look.
- Widgets, themes, materials and dashboards share one browser, opened from Add widget, Settings or the creator studio, with every built-in theme and seven starter dashboards ready to use without an account.
- Share a theme, material or dashboard with other homes, see how many homes use it, and take it down from its menu whenever you like.
- Pages on glasshome.app show what other homes have shared, and Send to my home puts one at the top of your browser.
- Save a theme or a material as a file and open it in another home's studio.
- Everyone in the home can pick their own theme, main dashboard, dock, blur and dark mode, and dark mode can follow the sunset or times you set.
- Choose per dashboard what each person can do: off, view or edit.
- The dashboard header is now a Header widget you can move, resize or remove, and a second Header with your own title and icon becomes a section heading for the widgets under it.
- Hold a widget to see more controls, like each light in a group, colours, modes and the days ahead.
- On a big monitor or TV the dashboard fills the whole screen with a 16-column wide-screen layout, starting from your desktop arrangement.
- While editing, switch between the phone, tablet, desktop and wide-screen layouts from one screen, and see which widgets a screen size is missing so you can place one with a tap.
- While editing, pinch a widget to resize it, scroll with a second finger, and drag a widget onto a dashboard in the dock to move it there.
- Setup is a new welcome screen that finds your Home Assistant by itself, names your home after it and fills in your name, so opening your dashboard takes a tap.
- In Settings you can add a sign-in name and password to your own account, so a wall tablet can sign in without Home Assistant.
- The first time you open your dashboard, a short tour shows you how to edit it, and you can replay it from Settings.
- After an update, a short slideshow shows what's new, and What's new in Settings, General shows it again.
- The demo is a whole house with seven dashboards, a family, a kitchen tablet and a live front door camera, and it keeps your changes for a day or until you choose Start over.
- New themes Retrowave and Chalkboard join the built-in set, Coral Reef is now Liquid Glass, Ocean Breeze is now Tide, and every built-in theme has a new background with its own night version.

### Changes

- The background is part of the theme now, and Settings, Theme is a shelf of themes that opens the creator studio.
- Without Pro, the creator studio opens fully so you can try every colour, picture and material on your dashboard; Pro is asked for only when you save.
- Press and hold the dock to start editing and hold it again when you are done, or long-press or right-click the dashboard background for Edit dashboard, Add widget and Settings.
- The dock looks the same on every page and while editing, turns a page at a time, and edit mode switches itself off after three idle minutes.
- In Settings, a bar above the dock always shows whether you are changing settings for This home or Just me.

### Improvements

- Widgets wear the same glass as the rest of the app, and a widget that is loading, crashed or needs permission keeps its shape and says what happened.
- Widgets can grow up to 8×8 with their text and icons, sensors draw their last day as a line, and widgets can show pictures from Home Assistant like a doorbell still.
- A widget with several lights, switches, locks or blinds says how many are on or open, and one tap brings them all to the same state.
- A light's colours are a row of whites and recent colours, a warm-to-cool bar and a colour disc.
- Switches and sliders that are on fill with your theme's colour under a plain white knob, so on and off read at a glance.
- A widget's glow spreads softly over the widgets beside it.
- Each theme in Settings shows who uses it, the home first and then each person's picture.
- Settings is calmer: the header says whether Home Assistant is connected, settings you changed stand out, and a Grid card sets how widgets move.
- The Home Assistant panel in Settings shows the address, the entity count and the diagram, with a sentence only when something is wrong.
- Settings, General has a Copy diagnostics button that copies the recent connection log, ready to paste into a bug report.
- A widget's page shows exactly what it can read or control in your home and who installed or updated it, and the library filters by what a widget works with.
- Installed widgets show which version they would update to.
- Buttons are clear glass and readable on every theme, and choices that run out of room wrap onto a second row.
- In light mode, the colours for success, a warning and a delete are deeper, so their text and buttons read on a white card.
- A pick in a widget's settings can be undone with the X on the field, and each row is named by what it holds.
- After setup, the little house stays on screen while your dashboard opens.
- A camera set to one stream type falls back to a lighter one when that stream cannot start.
- An uploaded background you had darkened fades toward your theme's colour, so it looks lighter in light mode.
- Icons draw together with the page, so Settings and lists stay still while they load or scroll.
- Dragging widgets is smoother, and switching between light and dark happens in one step.
- The moving backgrounds settle half a minute after you last touch the screen, and an untouched dashboard does less work, which is easier on a wall tablet's battery.
- Scrolling Settings with the Performant blur setting is smooth.

### Security

- Nobody on your network can create an account or a home on your GlassHome server by themselves; accounts come only from Home Assistant sign-in and your invites.
- Only your own Home Assistant can sign in to your GlassHome, and disconnecting it in Settings stops Home Assistant sign-in until you connect it again.
- After eight wrong passwords for a sign-in name, signing in with it pauses for ten minutes, and removing a person removes their name and password.
- A widget can no longer tell Home Assistant or a speaker to open a web address, so it cannot use them to send your data elsewhere.
- A widget you allowed to control one device can act only on that device, even if it asks for a whole floor or a labelled area.

### Fixes

- A setting you picked just for yourself shows Use home's in Settings, so you can see why a change for the whole home skips your screen and go back to it with a tap.
- Cameras that stream through Home Assistant play again, and live streams keep going past ten seconds.
- Album art from Music Assistant, Spotify, Plex, Jellyfin and other players shows in media widgets.
- People with limited access see their dashboard again when something in Home Assistant is named with only digits.
- If Home Assistant is still starting when you open the dashboard, GlassHome keeps trying on its own until it connects.
- Settings says the live link to Home Assistant is down only while the dashboard is really offline.
- Connecting to Home Assistant shows its progress next to the address, and the spinning Connecting box in the corner is gone.
- A switch that is off looks off.
- In light mode, text fields look ready to type in, and the dashboard opens without a dark flash.
- An empty dashboard's message is readable over any background.
- The app asks your home who you are once when it opens, so it opens sooner.

## 1.4.0-beta.15

### Fixes

- On a phone, holding a widget opens its card cleanly, without the dashboard menu popping up over it or text in the card getting selected.

## 1.4.0-beta.14

### Fixes

- Searching for an icon in a widget's settings finds every icon again, the same as for pages and the dock.

## 1.4.0-beta.13

### Improvements

- After setup, the little house stays on screen while your dashboard opens, its rooms going dark and light again until everything is ready.
- Without Pro, the creator studio opens fully so you can try every color, picture and material on your dashboard; Pro is asked for only when you save.
- The studio's Background tab puts Different at night, a Day and Night switch and the Look first, with Upload beside the pictures, so nothing sinks below a long list.
- Every built-in picture shows for both day and night, and Fine-tune sits at the top of the Colors and Material tabs.

### Fixes

- The edit and copy buttons on theme tiles in Settings open the creator studio again.
- The small text on a widget waiting for permission or showing an error is easier to read.
- Cards and widgets pick up the material's colour boost again.
- A row of choices that scrolls sideways keeps the one you picked in view.

## 1.4.0-beta.12

### Fixes

- A widget's glow spreads softly over the widgets beside it, where it used to stop in straight lines at their edges.
- A camera set to one stream type now falls back to a lighter one when that stream cannot start, and the diagnostics report says why each stream failed.

## 1.4.0-beta.11

### Improvements

- Switches and sliders that are on fill with your theme's colour under a plain white knob, so on and off read at a glance.
- New Frosted material adds a fine frost to the glass, Paper is matte with no glassy shine, and Neon is softer, lit from inside with a gentle glow at the edge.
- The creator studio's Material tab shows each material as a picture and opens up everything a material is made of, from the light's direction to a raised, pressed-in look, with switches and sliders that wear it as you tune.
- Save a material on its own as a file and open it in another home's studio, or take the material from any theme file.
- Materials have their own tab in the browser and their own pages on glasshome.app: try one on the theme you're wearing, or share yours and pick up to three things other homes can tune.

### Fixes

- A widget you allowed to control one device can only act on that device, even if it asks for a whole floor or a labelled area.

## 1.4.0-beta.10

### Improvements

- Widgets, themes and dashboards share one browser, opened from Add widget, Settings or the creator studio, with a tab for each and more loading as you scroll.
- The browser's Built in chip has every theme and seven starter dashboards that come with GlassHome, ready to use with no account.
- Share a theme or dashboard from its tile or its row in Settings, and see how many homes use it, with Copy link and Take down in its menu.
- Themes and dashboards shared by other homes have their own pages on glasshome.app, and Send to my home puts one at the top of your browser.
- Links inside the creator studio, like Open Settings, go where they say instead of staying put.
- Themes look the same everywhere: the same picture, colours and name in Settings, the browser and the creator studio.
- On a big monitor or TV the dashboard now fills the whole screen with a wide-screen layout of 16 columns, starting from your desktop arrangement.
- While editing, switch between the phone, tablet, desktop and wide-screen layouts from one screen, so you can arrange your phone dashboard from your computer.
- Edit mode tells you when widgets aren't on the screen size you're looking at, and puts one there with a tap.

### Fixes

- Holding a widget opens its extra controls faster, and works when your finger lands on one of its buttons.
- Holding a widget that has nothing more to show tells you so.
- A widget's extra controls open centred on it and use the room on screen, so a widget near the edge no longer gets a small panel you have to scroll.

## 1.4.0-beta.9

### Fixes

- Browsing and playing from Music Assistant, Spotify and other music libraries in media widgets works again.

## 1.4.0-beta.8

### Fixes

- If your dashboard takes a moment to open after setup, a message says so instead of leaving a frozen screen.
- Starting the demo takes about half a second instead of three, and reloading the page right after it keeps you on the welcome screen.

## 1.4.0-beta.7

### Improvements

- Setup is a new welcome screen: GlassHome finds your Home Assistant by itself, names your home after the one in Home Assistant, and fills in your name so opening your dashboard takes a tap.
- In Settings you can add a sign-in name and password to your own account, so a wall tablet can sign in without Home Assistant. After eight wrong passwords for a name, signing in with it pauses for ten minutes, and removing a person from your home removes their name and password.

### Fixes

- An empty dashboard's message is readable over any background.
- In light mode the dashboard no longer flashes dark for a moment while it opens.
- Nobody on your network can create an account or a home on your GlassHome server by themselves; accounts only come from Home Assistant sign-in and your invites.
- Only your own Home Assistant can sign in to your GlassHome, and only the name of your home can be changed from outside it. If you disconnect Home Assistant in Settings, signing in with it stops until you connect it again.

## 1.4.0-beta.6

### Fixes

- People with limited access see their dashboard again when something in Home Assistant is named with only digits.
- The tour's "Use it" step points at a widget that opens something when you hold it, and waits until your dashboard has one.
- Album art from Music Assistant, Spotify, Plex, Jellyfin and other players shows in media widgets.
- A widget can no longer tell Home Assistant or a speaker to open a web address, so it cannot use them to send your data elsewhere.

## 1.4.0-beta.5

### New Features

- A theme studio opens beside your dashboard, and your home wears the theme as you change it: start from a theme or a photo, then pick the background, accent, glass tint, corners and material (Frosted, Paper, Neon, Ink or Chalk). The background is now part of the theme, and themes can be shared as files with Export and Import.
- New themes: Retrowave and Chalkboard. Coral Reef is now Liquid Glass, Ocean Breeze is now Tide, and every built-in theme has a new background with its own night version.
- Everyone in the home can pick their own theme, main dashboard, dock, blur and dark mode, and dark mode can follow the sunset or times you set.
- Choose per dashboard what each person can do: off, view or edit.
- The first time you open your dashboard, a short tour shows you how to edit it; replay it from Settings.
- Holding a tile opens a sheet with what it has no room for, like each light in a group, colours, modes and the days ahead.
- Tiles can grow up to 8×8 with their text and icons, sensors draw their last day as a line, and widgets can show pictures from Home Assistant like a doorbell still.
- While editing, pinch a widget to resize it, scroll with a second finger, and drag a widget onto a dashboard in the dock to move it there.
- The demo is a whole house with seven dashboards, a family, a kitchen tablet and a live front door camera, and your changes stay until you choose Start over.

### Improvements

- Widgets wear the same glass as the rest of the app, and a widget that is loading, crashed or needs permission keeps its tile shape and says what happened.
- A tile with several lights, switches, locks or blinds says how many are on or open, and one tap brings them all to the same state.
- A light's colours are a row of whites and recent colours, a warm-to-cool bar and a colour disc.
- Settings is calmer: the header says whether Home Assistant is connected, settings you changed stand out, and a Grid card sets how widgets move.
- A widget's page shows exactly what it can read or control in your home and who installed or updated it; the library filters by what a widget works with.
- Buttons are clear glass and readable on every theme, and choices that run out of room wrap onto a second row.
- An uploaded background you had darkened now fades toward your theme's colour, so it looks lighter in light mode.

### Fixes

- Cameras that stream through Home Assistant's HLS feed play again, and live streams no longer stop after ten seconds.
- A tile with several locks no longer unlocks them all with one tap.
- Buttons inside widgets respond to taps again, and a scenes tile runs only the scene you tapped.
- The energy flow tile shows its house and power lines again.
- Dark mode schedules keep their time across daylight-saving changes, and the Dark mode switch no longer shakes.

## 1.4.0-beta.4

### Fixes

- Settings no longer claims the live link to Home Assistant is down while it is up; the note appears only while the dashboard is really offline, and it stops telling you to disconnect.
- Connecting to Home Assistant no longer leaves a spinning "Connecting" box in the corner; the status next to the address shows where it stands.
- If Home Assistant is still starting when you open the dashboard, GlassHome keeps trying on its own instead of staying offline until you reload.

### Improvements

- Settings has a "Copy diagnostics" button under General: one tap copies the recent connection log from both the server and this device (or opens the share sheet on a phone or tablet), ready to paste into a bug report.
- The Home Assistant panel in Settings and the connection step of setup say less: a healthy link shows the address, the entity count and the diagram, and a sentence appears only when something is wrong.

## 1.4.0-beta.3

### Dashboard

- The header is gone, and in its place sits a Header widget you can move, resize, or remove like any other. It shows your dashboard's name with the time, the weather and what is still on.
- Add a second Header anywhere in the grid, give it your own title and icon, and it becomes a section heading for the widgets under it.
- Press and hold the dock to start editing your dashboard, and hold it again when you are done; an Add widget button appears above the dock while you edit.
- The dock looks the same on every page and while editing, so it never jumps under your finger, and edit mode switches itself off after three idle minutes.

### Improvements

- Picking an image, icon, room or device in a widget's settings can now be undone: tap the X on the field, or tap your pick again.
- In light mode, the colours that mark success, a warning and a delete are deeper, so their text and buttons are readable on a white card.
- A widget's settings form labels the choices you pick from and names each row by what it holds instead of calling it "Item 1".
- The dock now turns a page at a time and never draws an icon half cut, however many dashboards you keep in it.
- Dragging widgets around in edit mode is smoother.
- Switching between light and dark happens in one step instead of settling twice.
- The Geometric Houses background holds still once it has drawn, so taps and panels over it stay quick.
- A dashboard with no widgets on it says so plainly, without a dashed box drawn around the message.

### Fixes

- A switch that is off now looks off; its knob used to stay filled with the accent colour in both positions.
- In light mode, text fields no longer look greyed out as though you could not type in them.

## 1.4.0-beta.2

### Fixes

- Widgets show their icons again; the beta before this one drew every widget icon blank.

## 1.4.0-beta.1

### Improvements

- Icons draw together with the page instead of popping in a moment later, so Settings and lists no longer jump while they load or scroll.
- The moving backgrounds (Geometric Houses, Abstract Pattern) settle half a minute after you last touch the screen, so a wall tablet stops working on them while nobody is looking.
- A dashboard nobody is touching does less work in the background, which is easier on a tablet's battery.
- Scrolling Settings with the Performant blur setting no longer stutters.

### Fixes

- The app no longer asks your home twice who you are when it opens.

## 1.3.1

### Improvements

- In People & Devices, each person's row shows how many screens they are signed in on, and opening the row lets you sign any of them out.

### Fixes

- The widget browser now shows every widget on the Hub; widgets past the first hundred were missing from the list and from search, and were never offered an update.
- In Settings, the Home Assistant and account rows keep their buttons on one line on a phone.

## 1.3.0

Everything from the 1.3.0 betas, rolled up for the stable channel. Since 1.2.0:

### New Features

- Give each person their own access: which rooms they see, whether they can control things, which sensitive devices (locks, alarm, cameras, garage) stay off limits, which dashboards they open, and whether their access ends on a date. Settings, People & Devices.
- Shared screens are now their own members: a kitchen tablet gets its own access, starts on its own dashboard, uses its own theme, and no longer borrows whoever paired it.
- Invite someone by link: they pick a password and land on the dashboards you gave them. Links work once and expire after 7 days; resend or cancel them from People & Devices.
- People you invited sign in with their own name, exactly as they typed it when they joined, from the "Local sign in" door on the welcome screen.
- Everyone can see their own row in People & Devices: what they have access to and where they are signed in.
- After this update, admins see a one-time note in People & Devices to review screens that were paired before it.

### Changes

- Limited access is enforced everywhere: people with limited access only see and control what you gave them, in the app and in every widget, and a change applies within a second. Removing someone signs them out of every device right away. When access ends, one clear screen says so, with "Sign in again" and "Sign out".
- People who cannot edit dashboards no longer see the edit and add-widget controls, and the server refuses edits from them. People limited to some dashboards only see those.
- Only admins can change the household theme, background, general settings, the Home Assistant address, remote access, pair devices, approve device codes, and install or remove widgets. Pictures follow the dashboard rule: people who can edit dashboards can add and delete them.
- Your Home Assistant login token now stays on the GlassHome server. The app, every widget, and every signed-in device reach Home Assistant only through GlassHome, so nothing in the browser ever holds the key.
- If GlassHome loses its link to Home Assistant (for example after a password reset there), admins see a banner with a one-tap "Sign in to Home Assistant" button; everyone else is told to ask someone who manages the home.
- People with limited access cannot use energy dashboards or edit entity settings yet; full members and admins are unaffected.

### Improvements

- Panels that open over the dashboard, like widget settings, adding a person, or pairing a screen, now scroll inside themselves. On a wall tablet a long form no longer pushes its buttons off the bottom of the screen, and the close button is easier to hit.
- In Settings, a group's label now sits right above its own rows instead of floating under the card title.

### Security

- Someone guessing a password or an invite link can no longer dodge the sign-in limit by faking their address.

### Fixes

- Turning on automatic widget updates, or approving a widget's new permissions, now takes effect straight away. It used to sit and wait for the next scheduled check, up to six hours later.
- Your dashboard now loads at full speed when your home has no internet. It used to sit on "Updating widgets" and then show an empty screen for up to half a minute before your widgets appeared, even though every widget was already on your box.
- When a widget update fails, the message now names the widget and says why, instead of just counting a failure.

## 1.3.0-beta.8

### Security

- Someone guessing a password or an invite link can no longer dodge the sign-in limit by faking their address.

### Fixes

- In Settings, a group's label now sits right above its own rows instead of floating under the card title.
- When a widget update fails, the message now names the widget and says why, instead of just counting a failure.

## 1.3.0-beta.7

### Fixes

- Turning on automatic widget updates, or approving a widget's new permissions, now takes effect straight away. It used to sit and wait for the next scheduled check, up to six hours later.
- Your dashboard now loads at full speed when your home has no internet. It used to sit on "Updating widgets" and then show an empty screen for up to half a minute before your widgets appeared, even though every widget was already on your box.

## 1.3.0-beta.4

### Improvements

- Panels that open over the dashboard, like widget settings, adding a person, or pairing a screen, now scroll inside themselves. On a wall tablet a long form no longer pushes its buttons off the bottom of the screen, and the close button is easier to hit.

## 1.3.0-beta.1

### New Features

- Give each person their own access: which rooms they see, whether they can control things, which sensitive devices (locks, alarm, cameras, garage) stay off limits, which dashboards they open, and whether their access ends on a date. Settings, People & Devices.
- Invite someone by link: they pick a password and land on the dashboards you gave them. Links work once and expire after 7 days; resend or cancel them from People & Devices. They sign in with their own name from the "Local sign in" door on the welcome screen.
- Shared screens are now their own members: a kitchen tablet gets its own access, starts on its own dashboard, uses its own theme, and no longer borrows whoever paired it.
- Everyone can see their own row in People & Devices: what they have access to and where they are signed in. When access ends, one clear screen says so, with "Sign in again" and "Sign out".
- After this update, admins see a one-time note in People & Devices to review screens that were paired before it.

### Changes

- Your Home Assistant login token now stays on the GlassHome server. The app, every widget, and every signed-in device reach Home Assistant only through GlassHome, so nothing in the browser ever holds the key.
- If GlassHome loses its link to Home Assistant (for example after a password reset there), admins see a banner with a one-tap "Sign in to Home Assistant" button; everyone else is told to ask someone who manages the home.
- Admins only: changing the household theme, background and general settings, installing or removing widgets, changing or disconnecting the Home Assistant address, turning remote access on and off, and pairing devices or approving device codes.
- People who cannot edit dashboards no longer see the edit and add-widget controls, and people limited to some dashboards only see those. Pictures follow the same rule: whoever can edit dashboards can add and delete them, and clearing out unused pictures is left to admins.
- Removing someone signs them out of every device right away, and a change to what someone can see applies within a second.
- People with limited access cannot use energy dashboards or edit entity settings yet; full members and admins are unaffected.

## 1.2.0

Everything from the 1.2.0 beta, rolled up for the stable channel. Since 1.1.3:

### New Features

- Settings has a new Media section: how much room your pictures take, a row of the ones you added most recently, and an Upload button. "Browse library" opens the full collection a page at a time, where you can see any picture full size and delete the ones no widget is using. Household admins can also raise or lower how much can be stored.
- A new Picture Frame widget shows your own photos on a dashboard, one at a time or as a slideshow that fades from one to the next.

### Improvements

- Very large background photos are now turned away instead of being opened. A wallpaper over roughly 40 megapixels, a long panorama or a big scan, could eat enough memory to slow your home down or take the dashboard offline while it loaded. If yours is refused, scale it down in any photo app and upload it again.

## 1.2.0-beta.1

### Changes

- Settings has a new Media section: how much room your pictures take, a row of the ones you added most recently, and an Upload button. "Browse library" opens the full collection a page at a time, where you can see any picture full size and delete the ones no widget is using. Household admins can also raise or lower how much can be stored.
- A new Picture Frame widget shows your own photos on a dashboard, one at a time or as a slideshow that fades from one to the next.
- Very large background photos are now turned away instead of being opened. A wallpaper over roughly 40 megapixels, a long panorama or a big scan, could eat enough memory to slow your home down or take the dashboard offline while it loaded. If yours is refused, scale it down in any photo app and upload it again.

## 1.1.3

### Changes

- Widget SDK bumped to 1.11.0.

## 1.1.2

### Bug Fixes

- Widgets no longer reload from scratch when you come back to the dashboard tab or after you place, remove, or edit another widget. Open sections and scroll positions stay where you left them, and to-do widgets stop flashing a "Widget unmounted" error while their list refreshes.

## 1.1.1

### Bug Fixes

- Fixed build flag handling; the dashboard loads a little lighter.

## 1.1.0

Everything from the 1.1.0 betas, rolled up for the stable channel. Since 1.0.0:

### New Features

- Widgets can live on some screen sizes and not others: your phone dashboard can stay short while your desktop stays full.
- The widget browser shows a picture of each widget before you install it, in light and dark.
- Setup and Settings draw how your home connects (your browser, GlassHome, Home Assistant) and mark the link that is failing.
- Widgets can show your Home Assistant calendars and to-do lists, within the permissions you granted.

### Improvements

- Widgets respect the smallest and largest sizes their author set.
- Rearranging a dashboard saves gesture by gesture, and two people can rearrange the same dashboard at once without overwriting each other.
- Setup names the connection that failed, warns when a Home Assistant address won't work from outside your home, and if your device can't open Home Assistant's sign-in page within a few seconds it brings you back and suggests the IP address.
- Settings and notifications read more calmly: quieter badges, names and roles on one line, short titles with the detail underneath.
- Reduced-transparency mode and the Midnight Glass theme look right inside widgets.

### Security

- A widget can only reach the devices you approved when you installed it. No catalog widget misused this and your Home Assistant password was never exposed, but a widget you installed could have controlled more than you allowed.
- A website you visit can no longer reach your dashboard on your behalf, and adding a widget from a typed address can no longer make your GlassHome server fetch from your own network.
- Remote-access tokens are no longer sent to the browser.

### Bug Fixes

- A widget whose settings could not be upgraded keeps them instead of falling back to defaults.
- Updating all widgets at once asks for permission when one of them wants new access.
- Sensor history charts keep drawing when a second widget shows the same sensor.
- The custom theme colour picker shows the right swatch for strongly coloured shades.
- Going back during setup no longer lands on a blank step; help links open the right page.

## 1.1.0-beta.7

### Bug Fixes

- Signing in with `http://homeassistant.local:8123` works again. Since beta.1, pressing Continue after entering Home Assistant by name sent your browser to an address only the add-on itself could reach, so the page never loaded and nothing explained why. Your browser is now sent to exactly the address you typed.
- If your device can't open Home Assistant's sign-in page within a few seconds, the setup screen brings you back and suggests using the IP address, instead of leaving you waiting on a blank page.

## 1.1.0-beta.6

### Bug Fixes

- Sensor history charts keep drawing when a second widget shows the same sensor. Removing one of the two used to clear the shared history, and the widget still on screen quietly stopped adding new readings until you reloaded.
- The custom theme colour picker shows the right swatch for strongly coloured shades, instead of one slightly off from the colour actually applied.

### Security

- A website you visit can no longer talk to your dashboard on your behalf. A page hosted on a domain named to look like a home network address could reach your GlassHome server while you were signed in, and read what it returned.
- Adding a widget from a hand-typed address can no longer be used to make your GlassHome server fetch from addresses on your own network or from the machine it runs on.

## 1.1.0-beta.5

### Bug Fixes

- To-do list widgets show your lists again. Widgets that ask Home Assistant for a list, like your to-dos, could send the question but never receive the answer, so they sat empty. The answer now reaches them, and only for the lists you granted access to.

## 1.1.0-beta.4

### Bug Fixes

- Calendar widgets show your events again. Since beta.2, widgets that display Home Assistant calendars came up empty, because the way they read calendar data was closed off when widget permissions were tightened. They now have a proper way to read calendars, and it stays inside the permissions you granted.
- Help and documentation links in the app open the right page again instead of landing on a missing one.

## 1.1.0-beta.3

### Bug Fixes

- Your dashboard connects to Home Assistant again. On beta.2 it could sit on "reachable but not connected" forever: GlassHome reached your home, then no devices ever arrived and nothing on the dashboard worked.
- When Home Assistant answers but the live connection isn't up, the dashboard now says so and points at Disconnect and connect again, instead of telling you to try reconnecting, which was not something you could do from that screen.

## 1.1.0-beta.2

### Bug Fixes

- Widgets work again. In beta.1 they either showed an error tile or looked normal and did nothing: tapping a light or a switch did not reach your home, and widget settings would not save.
- Widget previews in the browser render again, and at the size the widget will actually be on your dashboard rather than a size smaller.

### Security

- A widget can now only reach the devices you approved when you installed it. Previously a widget could bypass those permissions and control anything in your home. No widget in the catalog did this, and your Home Assistant password was never exposed, but a widget you installed could have.

## 1.1.0-beta.1

### New Features

- Widgets can now live on some screen sizes and not others. Adding a widget asks whether it should appear on every size or only the one you're using, and removing one asks the same, so your phone dashboard can stay short while your desktop stays full.
- The widget browser shows a picture of each widget before you install it, rendered in both light and dark.
- Setup and Settings now draw how your home connects: your browser, GlassHome, and Home Assistant, with the link that is failing marked so you can see where a connection stopped rather than guessing.

### Improvements

- Widgets now respect the smallest and largest sizes their author set, so resizing can no longer squash one below the size it needs to be readable.
- Moving and resizing widgets now saves more reliably: each finished gesture is stored on its own, so a flaky connection can no longer lose a whole dashboard's arrangement.
- Two people can rearrange the same dashboard at the same time without overwriting each other's whole layout. Each widget keeps the position it was given last, and a widget one person removes stays removed.
- Setup names the connection that failed instead of showing a generic error, warns you when a Home Assistant address will not work from outside your home, and points a stuck sign-in at Quick Connect.
- Home Assistant addresses ending in `.local` now work for browser sign-in.
- Going back in your browser during setup no longer lands you on a blank step.
- Settings reads more calmly: quieter device badges, member names and their roles on one line, and a count beside the entity list.
- Notifications that were one long line are now a short title with the detail underneath.
- Widgets look right again with reduced-transparency mode on, and the Midnight Glass theme matches the rest of the palette.

### Bug Fixes

- A widget whose settings could not be upgraded no longer loses them. Previously a failed upgrade replaced your configuration with the widget's defaults and saved that over the original.
- Updating a widget's settings no longer looks at another household's copy of that widget when deciding which version it is on.
- Updating all widgets at once now asks for permission when one of them wants new access, instead of skipping the question.
- Remote-access tokens are no longer sent to the browser. They stayed on your GlassHome box, but they were included in a settings response where nothing needed them.
- Signing in stops with a clear error if Home Assistant cannot be recorded properly, rather than continuing into a half-connected state.

## 1.0.0

GlassHome v1. Everything since 0.10.0:

### New Features

- A short, personal welcome note the first time you open GlassHome.
- Add a phone or tablet by scanning a QR code, with no tokens to copy. Devices without a camera can enter a 6-digit code on an on-screen numpad instead, and you see clear progress while it connects.
- Settings now tells you when a newer version of GlassHome is available, showing the version you're on and the one to update to.
- Widgets can use icons from any icon set, not just a small built-in selection. Icons are cached on your box after first use, so they keep working offline, and they no longer flicker or shift while you scroll.
- Turn off every light or lock every door straight from the dashboard header: the lights and lock chips are now buttons.

### Improvements

- The dashboard's frosted-glass blur is faster and lighter, especially with many widgets on screen. A new Blur setting lets you choose: Performant (the new default, the same look at a fraction of the cost), Dynamic (real-time and most accurate, heaviest on the device), or None (solid surfaces, the lightest option).
- Remote access lives in one place: a single card for the managed GlassHome tunnel and your own addresses (a home reverse proxy, a VPN, or your own tunnel). A reverse proxy at home is free; a public address needs Pro.
- Album art and camera images load over remote access too, not just on your home network.
- No more dead ends when you're away: if Home Assistant can't be reached, that option is clearly marked unavailable with what to do instead, rather than a browser error page.
- A redesigned sign-in screen with clear, colour-coded options, the best one for your situation highlighted, your home's name shown, and your Home Assistant address filled in for you.
- Browsing and adding widgets share one cleaner card layout, with a tidy search-and-filter bar and a side-by-side view of the widget you're inspecting.
- The Area widget was redesigned as a clean column of tiles, making each light, switch, and sensor easier to see and tap.
- Installing a community widget shows one clear permission dialog instead of two, listing exactly what it wants access to, with a "How widgets are kept safe" explainer.
- Pro now covers your whole home: when one member has Pro, every member, kiosk, and family phone gets Pro too, and it keeps working for two weeks if your home goes offline.
- Settings shows you and your home together in a single household card, and the Devices screen groups connected devices by person and clears out stale sessions.
- Widgets download as smaller, faster bundles and update automatically after you upgrade.
- Badges and buttons across Settings got a visual refresh: frosted status chips, polished gradient Pro and Early Bird badges, and pill-shaped buttons. Dropdown menus have a consistent size and no longer waste space on mobile.
- The dashboard header temperature matches the unit you set in Home Assistant, switching between °C and °F with it.

### Security

- Community widgets ask permission before touching your home and can only do what you approve; if a widget ever tries to do more, the attempt is blocked and you get a notification. Each widget runs in its own isolated space, can't interfere with the rest of your dashboard, and can never send your home's data anywhere except your Home Assistant and GlassHome. Widgets never see your Home Assistant login, and your Home Assistant token is no longer handed to the browser. A help page explains, in plain language, what widgets can and cannot do: glasshome.app/docs/widget-security.

### Fixes

- Signing in with your GlassHome account reliably lands you on your home and your dashboards, instead of an empty page or a duplicate "Home". Connecting your account from Settings fixes accounts stuck on earlier versions and cleans up the duplicate profile automatically. Failed sign-ins now show a clear message instead of a silent dead end.
- Home Assistant admins are admins in GlassHome too, so you can manage your home's members; your role updates on your next sign-in. Every home always has a dashboard, restored on next sign-in if yours was missing.
- Sign-in works behind a reverse proxy that terminates HTTPS, and Home Assistant error messages show the real text instead of "[object Object]".
- Notification banners show the correct colours in light mode and under custom themes.
- Performant Blur (the default) now works on iPhone, iPad, and Mac. Changing your background updates the frosted glass instantly, and the frosted look is identical in every blur mode.
- Widgets size correctly across more tile shapes, no longer look too small right after the opening animation, and "ghost" tiles no longer linger in empty slots.
- Reduce Blur and Reduce Motion now apply inside widgets too, and in dark mode widgets follow your custom theme's colours and corner roundness.
- A widget that fails to auto-update quietly retries once before showing an error, and widgets no longer freeze when switching between dashboards.
- The interactive demo loads with every widget fully styled, and each visitor gets their own private demo that tidies itself up afterward.
- The Home Assistant logo was updated to its current mark, and the icon next to a page's title is properly centred.

## 1.0.0-beta.12

### Improvements

- Settings now tells you when a newer version of GlassHome is available. The General section shows your current version, and a badge appears with the version to update to when there's a newer release.

### Fixes

- Notification banners now show the correct colors in light mode and under custom themes, instead of looking washed-out grey.

## 1.0.0-beta.11

### Improvements

- Badges and buttons across Settings got a visual refresh for a cleaner, more consistent look: frosted status chips, polished gradient Pro and Early Bird badges, and pill-shaped buttons.
- Entity and area pickers now only load live data while they're open, so opening Settings feels lighter and snappier.

### Fixes

- Fixed Home Assistant sign-in failing when GlassHome runs behind a reverse proxy that terminates HTTPS.
- Home Assistant error messages now show the real text instead of "[object Object]".

## 1.0.0-beta.10

### Improvements

- Settings now shows you and your home together in a single household card, instead of two separate "You" and "Your Home" cards.
- The Devices screen groups your connected devices by person and clears out stale sessions, so the list stays tidy.
- The Remote Access settings got a visual refresh: the managed tunnel and your own addresses are now clearly separated with icons and dividers.

### Fixes

- Widgets now size correctly across more tile shapes. State cards size to the tile's height as well as its width, so they no longer look cramped or oversized.
- Fixed "ghost" widget tiles that could linger in empty slots, and gave every widget slot the same consistent look.
- Updated the Home Assistant logo to its current mark.

## 1.0.0-beta.9

### Improvements

- Adding a phone or tablet is now as easy as scanning a QR code. Open the new device dialog, scan the code with the new device, and confirm with one tap, no sign-in or typing needed. Devices without a camera can enter a 6-digit code instead, with an on-screen numpad for touch screens. While a device is connecting you now see clear progress indicators instead of a frozen screen.
- The sign-in screen now fills in your Home Assistant address for you, taken from your home's settings, so there's one less thing to type. You can still change it if you need to. The welcome screen also fits better on short screens instead of pushing content off the bottom.
- The Area widget was redesigned. It now shows your room's controls as a clean column of tiles, making each light, switch, and sensor easier to see and tap.
- Installing a community widget now shows one clear permission dialog instead of two back-to-back popups. It lists exactly what the widget wants access to, with a "How widgets are kept safe" explainer if you want the details.
- Widgets can now use icons from any icon set, not just a small built-in selection. Icons are cached on your box after first use, so they keep working offline. Icons also no longer flicker or shift while you scroll.
- Widgets now download as smaller, faster bundles and update automatically after you upgrade.
- The dropdown menus in Settings now have a consistent size and no longer waste space on mobile.

### Fixes

- Performant Blur (the default frosted-glass mode) now works on iPhone, iPad, and Mac. Before, glass surfaces on those devices showed no blur at all.
- Changing your background now updates the frosted glass instantly, instead of showing the old background's frost until you reloaded.
- The frosted-glass look is now identical in every blur mode, with the same strength and tint everywhere. Kiosks and tablets also get their frost instantly after a reload instead of re-computing it.
- Widgets no longer appear slightly too small right after the dashboard's opening animation.

## 1.0.0-beta.8

### Fixes

- Album art and camera images now load when you're away from home, not just on your home network. Media-player widgets show cover art and camera widgets show their picture over remote access, the same as at home.

## 1.0.0-beta.7

### Improvements

- The dashboard's frosted-glass blur is now faster and lighter, especially when you have many widgets on screen. A new Blur setting lets you choose how it looks: Performant Blur (the new default, the same frosted look at a fraction of the cost), Dynamic Blur (real-time and most accurate, but heaviest on the device), or No Blur (solid surfaces, the lightest option).
- The lights and lock summary in the dashboard header are now two buttons. Tap the lights chip to turn off every light in view, or the lock chip to lock every door, right from the dashboard.

### Fixes

- The icon next to a page's title is now properly centered.

## 1.0.0-beta.6

### Improvements

- Remote access now lives in one place. Settings has a single "Remote access" card covering both the managed GlassHome tunnel and your own addresses (a home reverse proxy, a VPN, or your own tunnel). A reverse proxy on your home network is free; a public address needs GlassHome Pro.
- The sign-in screen was redesigned. The ways to sign in are now clear, colour-coded cards, with the best one for your situation highlighted: Home Assistant at home, your GlassHome account when you're away. It also shows your home's name so you know where you're signing in.
- No more dead ends when you're away from home. If Home Assistant can't be reached, that option is clearly marked unavailable with what to do instead, rather than dropping you on a browser error page.

### Fixes

- A widget that fails to auto-update now quietly retries once before showing an error.

## 1.0.0-beta.5

### Improvements

- Browsing and adding widgets got a cleaner, more consistent look. The widget browser ("Get more widgets") and the add-widget picker now share the same card layout, with a tidy search-and-filter bar and a side-by-side view for the widget you're inspecting.
- Pro now covers your whole home. When one member has Pro, every member, kiosk, and family phone gets Pro features too. If your home goes offline, Pro keeps working for two weeks before it steps down.
- After you sign out, the setup screen remembers and pre-fills your last Home Assistant address, so reconnecting is one less thing to type.

### Fixes

- The Reduce Blur and Reduce Motion accessibility settings now apply inside widgets too, not just the rest of the app.
- In dark mode, widgets now follow your custom theme's colors and corner roundness instead of falling back to the defaults.

## 1.0.0-beta.4

### Improvements

- Set a light's color with a new color wheel and brightness slider — pick any hue and shade at a glance instead of fiddling with sliders.
- The energy widget has a cleaner, redesigned look that makes it easier to see how power flows through your home.
- If a sign-in attempt doesn't go through, you can simply try again — failed attempts no longer leave you stuck.

### Under the hood

- Security and stability hardening.

## 1.0.0-beta.3

### Fixes

- Signing in with your GlassHome account now takes you to your home and your dashboards. Before, it could land you on an empty page or quietly create a second "Home".
- Connecting your GlassHome account from Settings now works for accounts that got stuck on earlier versions, and the duplicate profile the old bug created is cleaned up automatically when you reconnect.
- When a sign-in or account connection fails, you now see a clear message explaining what to do instead of a silent dead end or a confusing "invalid code".
- Home Assistant admins are now admins in GlassHome too, so you can manage your home's members. Your role updates the next time you sign in.
- Every home always has a dashboard. If yours was missing one, it comes back on your next sign-in.
- Widgets no longer freeze when switching between dashboards.

## 1.0.0-beta.2

### Security

- Community widgets now ask permission before touching your home. When you install a widget that uses your devices, you see exactly what it wants ("Control your lights") and approve it. The widget can only do what you approved, and if it ever tries to do more, the attempt is blocked and you get a notification.
- Widgets can no longer send your home's data anywhere except your Home Assistant and GlassHome, and they never see your Home Assistant login. Each widget runs in its own isolated space and can't interfere with the rest of your dashboard.
- A new help page explains, in plain language, what widgets can and cannot do: glasshome.app/docs/widget-security.

## 1.0.0-beta.1

### Improvements

- The temperature in your dashboard header now matches the unit you set in Home Assistant. Switch between °C and °F in Home Assistant and the header follows.

### Security

- Your Home Assistant access token is no longer handed to the browser. Nothing changes in how you use the dashboard; your connection is just better protected.

## 0.10.0

Stable release. Everything from the 0.10.0 betas:

### New Features

- Sign in with a GlassHome account. Start the sign-in from settings and approve it by entering a short code at glasshome.app/link. Your dashboard knows you across devices, no password typed on the TV or tablet.
- GlassHome Pro. Community widgets and custom theming are now part of Pro. Free dashboards keep the full built-in widget set; a clear upgrade prompt appears when you reach for a Pro-only feature.
- Editing your dashboard is clearer: the page dims behind the widgets, each widget gets crisp corner buttons for move, remove, and resize, and holding a widget opens its settings directly.
- Try a demo home. From the welcome screen you can explore a fully populated dashboard, Pro features included, before connecting your own Home Assistant.
- Pair a second screen with Quick-Connect. A kiosk or extra tablet shows a short code you confirm once, instead of copying tokens by hand.
- Theme cards in the theme picker now show each theme's actual background and color palette, plus a new sharp Monochrome look with a diamond grid background and a scattered-trees pattern for Forest Zen.
- Icons now load without an internet connection. Entity, area, and dock icons come straight from your own server instead of an external icon service.

### Improvements

- Redesigned welcome and setup. A calmer, conversational onboarding walks you through connecting your home one step at a time.
- Reworked Settings. Your account and your home live in clearly separated cards, Settings → Your Home lists every member with their role, and a new "Reduce Motion" toggle dials back animations.
- Widgets you drop on the dashboard appear at a readable size by default instead of the 1x1 minimum.
- Searching for an entity by its friendly name works in every widget picker.
- Faster installs and updates. The add-on download is about a third smaller.

### Bug Fixes

- Upgrading from 0.9.x preserves your dashboards, placed widgets, and custom themes.
- Homes sharing one server are fully separated: community widgets, custom themes, and background updates belong to your home only.
- Dashboard reconnects to Home Assistant automatically after the app comes back from the background.
- Drag and resize work immediately after adding the first widget to a fresh dashboard.
- Batteries widget shows your batteries on setups where it used to come up empty.

## 0.10.0-beta.7

### Improvements

- The demo now includes Pro features: browse community widgets and create custom themes without a subscription, so you can see everything GlassHome offers before connecting your home.
- Demo-only installs now put "Demo mode" front and center on every sign-in screen. Home Assistant and Quick Connect are shown disabled with a notice instead of leading you into a connection that isn't available.

### Bug Fixes

- Your Pro plan now shows as a single PRO badge in Settings → Account instead of a row of one-letter badges.

## 0.10.0-beta.6

### New Features

- Editing your dashboard is clearer: the page dims behind the widgets, each widget gets crisp corner buttons for move, remove, and resize, and holding a widget opens its settings directly.
- Try GlassHome without a Home Assistant connection. The setup screen now offers "Or try the demo", which drops you into a shared demo home you can explore freely.
- Theme cards in the theme picker now show each theme's actual background and color palette, so you can see what you're picking before you apply it.
- New sharp Monochrome look with a rotated diamond grid background, and a new scattered-trees pattern for Forest Zen.
- Icons now load without an internet connection. Entity, area, and dock icons come straight from your own server instead of an external icon service.

### Improvements

- The Your Home settings section is tidier: flatter layout, a clear person icon for members, and the Add Link button where you expect it.

### Bug Fixes

- Installing a widget from the Widget Browser now updates the card immediately to "Installed", no need to reopen the dialog.
- Approving a new device while signed out no longer dead-ends on a GlassHome-only login page; you're taken through setup and back to the approval screen.
- Background patterns are easier to see, and changing themes no longer resets your background color.
- Uploading a custom background now shows the Pro upgrade prompt up front instead of quietly accepting a file you can't use.

## 0.10.0-beta.5

### New Features

- See who's in your home. Settings → Your Home now lists every member with their name, email, and role.

### Improvements

- Changing the dashboard background now shows the Pro lock up front. Free dashboards see lock badges on background options and an upgrade prompt, instead of clicks that silently did nothing.

### Bug Fixes

- Custom themes created on 0.9.x are back. If your saved themes disappeared from the theme editor after upgrading, they reappear and can be edited again.
- Homes sharing one server are now fully separated: community widgets and custom themes belong to your home only and no longer show up for other households on the same install.
- Background widget updates run for every home on a shared server, not just the first one.

## 0.10.0-beta.4

### Bug Fixes

- Your dashboard shows up again after upgrading. Some upgraded installs opened to a blank screen and widgets you added vanished on save; your existing dashboard and widgets now appear, and edits stick.

## 0.10.0-beta.3

### Bug Fixes

- Home Assistant reconnects after upgrading. If an upgrade left your dashboard signed in but showing no devices, sign in to Home Assistant again and the connection is restored automatically, or set the address under Settings (which now saves correctly).

## 0.10.0-beta.2

### Bug Fixes

- Upgrading from an earlier version no longer fails to start. Your existing dashboards and placed widgets carry over into the new accounts setup instead of being lost.

## 0.10.0-beta.1

### New Features

- Sign in with a GlassHome account. Open settings, start the sign-in, and approve it by entering the short code at glasshome.app/link. Your dashboard then knows who you are across devices, no password typed on the TV or tablet.
- GlassHome Pro. Community widgets and custom theming are now part of Pro. Free dashboards keep the full built-in widget set; an upgrade prompt appears when you reach for a Pro-only feature.
- Try a demo home. From the welcome screen you can explore a fully populated dashboard with sample rooms and devices before connecting your own Home Assistant.
- Pair a second screen with Quick-Connect. A kiosk or extra tablet shows a short code you confirm once, instead of copying tokens by hand.

### Improvements

- Redesigned welcome and setup. A calmer, conversational onboarding walks you through connecting your home one step at a time, with a smoother brand intro.
- Reworked Settings. Your account and your home now live in clearly separated cards, every section shares the same rounded, layered look, and corners follow the radius you pick in the theme editor.
- New "Reduce Motion" toggle in settings. Turn it on to dial back animations across the dashboard.
- Settings sections and widgets ease in with a gentle staggered entrance instead of appearing all at once.
- Faster installs and updates. The add-on download is about a third smaller, so upgrades land quicker.

## 0.9.7-beta.5

### Improvements

- Widgets you drop on the dashboard now appear at a readable size by default. Climate, light, clock, cover, batteries land at 2x2 instead of the 1x1 minimum; weather and media-player at 3x2; area and camera at 3x3. You can still resize each tile as before.
- Analogue clock now shows the date underneath the dial when you turn on "Show Date" in widget settings. The toggle is visible in both digital and analogue clock modes.
- Widget Browser icons (Settings → Browse Widgets) are legible. They used to render as muddy brown.

## 0.9.7-beta.4

### Bug Fixes

- Adding an external link to the dock now works. The button silently failed on installs served over plain HTTP on the LAN.
- The Home Assistant server URL field shows your saved URL after you leave settings and come back. The stale "Save" button that could overwrite your reverse-proxy URL with the default is gone.
- Light-mode widget picker icons are legible. They used to render as muddy brown on cream.
- The widget picker search box clears itself between adds, so you no longer see a stale query when reopening the dialog.
- Analog clock hour marks are visible in light mode. They used to render in white-on-cream and disappear.
- Widgets with multiple entities (lights, switches, sensors, etc.) show a comma-separated list of friendly names as the default title instead of only the first entity's name.

## 0.9.7-beta.3

### Bug Fixes

- Editing a placed widget now shows the full entity list again. The "No entities found" message that appeared when reopening a widget's settings is gone.
- Searching for an entity by its friendly name works in every widget picker. Typing "Solar Power" finds your sensor whether you remember the entity_id or not.
- Newly-created Home Assistant areas appear in the area widget picker live, without restarting the dashboard.

## 0.9.7-beta.2

### Improvements

- First update after this release pulls a single multi-architecture image instead of two separate ones, so future updates download faster.

## 0.9.7-beta.1

### Bug Fixes

- Drag and resize work immediately after adding the first widget to a fresh dashboard. No more refresh-or-add-second-widget workaround.
- Batteries widget now shows your batteries. Some setups previously saw an empty widget even when Home Assistant had battery entities.
- Dashboard reconnects to Home Assistant automatically after the iPad app comes back from the background. You no longer have to open Settings to bring widgets back to life.
- After upgrading to a new dashboard release, your widgets update and load on first paint with a brief "Updating widgets…" splash. No more opaque "Failed to load widget" toasts. If the hub is unreachable, the splash gives up after 10s and any incompatible tile shows a one-click "Update" button.
- Background widget auto-updates actually run now. They had been silently skipped on every paired install.

## 0.9.6

### Improvements

- Widget colors are more vibrant, especially at low opacity and in dark mode. Icons stay readable against their tinted backgrounds.
- Climate widget mode colors (heat, cool, auto, off) render distinctly in both light and dark themes instead of washing out.

### Bug Fixes

- Widgets that need a newer dashboard than yours no longer get auto-installed and broken. Auto-update now skips incompatible versions and tells you why.
- Climate widget no longer crashes when debug info is open.
- Widget tiles render correctly on existing dashboards after updating.
- Updating to a new dashboard release no longer leaves older bundled code lingering in your browser's cache. Updates take effect on first reload.

## 0.9.6-beta.3

### Bug Fixes

- Updating to a new dashboard release no longer leaves older bundled code lingering in your browser's cache. The dashboard now ships with versioned bundle names so updates take effect on first reload.

## 0.9.6-beta.2

### Bug Fixes

- The previous beta could fail to load widgets on existing dashboards because of an internal version mismatch between bundled and installed pieces. Widget tiles render correctly again after updating.

## 0.9.6-beta.1

### Improvements

- Widget colors are more vibrant, especially at low opacity and in dark mode. Icons stay readable against their tinted backgrounds.
- Climate widget mode colors (heat, cool, auto, off) now render distinctly in both light and dark themes instead of washing out.

### Bug Fixes

- Widgets that need a newer dashboard than yours no longer get auto-installed and broken. Auto-update now skips incompatible versions and tells you why.
- Climate widget no longer crashes when debug info is open.

## 0.9.5

### New Features

- Drag a widget into the top or bottom edge of the screen and the page autoscrolls. Long dashboards no longer require dropping a tile mid-move.
- Active dashboard in the dock is highlighted by a sliding pill indicator that animates between items.
- Mobile bottom-sheet rebuilt in-house: smoother drag-to-dismiss with velocity, proper keyboard avoidance, nested sheets, and popovers that no longer fight the stacking context.

### Improvements

- Mobile widget gestures redesigned. Tap toggles, long-press (500 ms with haptic bump on supported devices) opens the detail dialog. Fine control — sliders, color, presets — lives in the dialog. Page scroll over widgets is now snappy and predictable. Mouse and pen retain in-tile tap, hold, and slide.
- Edit mode pickup on mobile requires a 300 ms long-press with haptic confirmation, so a quick swipe through the dashboard no longer accidentally grabs a tile. Page scroll passes through the gaps between widgets.
- Resize handle hit target enlarged to 44×44 (visual grip unchanged), so even 1×1 tiles are resizable with a finger.
- Settings "Home Assistant" section uses the Home Assistant logo. Status chips on the dashboard and settings are now compact and consistently sized.
- Empty dashboards scroll and center properly in the viewport.

### Bug Fixes

- Widgets react to Home Assistant state changes in production again. Tapping a widget would toggle the entity in HA but the dashboard UI stayed frozen until refresh — a vendor-build module duplication caused entity subscriptions to never be sent.
- Background layer tracks the large viewport on mobile (100lvh) so it no longer repaints when browser chrome collapses on scroll.
- Web theme defaults to dark so the browser experience matches the native shell.
- Widget picker config dialog no longer flickers on close.
- Stale signal write during grid teardown silenced.

### Under the Hood

- @glasshome/ui 0.2.1 → 0.2.2 (drops @corvu/drawer)
- @glasshome/widget-sdk 0.3.4 → 0.3.7 (gesture grammar split by pointer type, touch-action derived from config)
- @glasshome/sync-layer 0.1.9 → 0.1.10 (duplicate-instance detection guards)
- Hub bearer auth restored for the CLI publish flow (server-side fix after better-auth 1.6 bump)
- CI bumped to bun 1.3.11 to match local

## 0.9.4

### Under the Hood

- Updated authentication library and validation framework — eliminates a class of startup crashes caused by dependency drift between local builds and CI
- Bundled weather demo content now ships with the dashboard out of the box

## 0.9.3

### Bug Fixes

- Fixed demo mode failing to start on fresh installs

## 0.9.2

### New Dashboard Header

- Glass header on every dashboard with the dashboard name and icon, time-of-day greeting, current date and time
- Live weather (temperature and condition) from your Home Assistant `weather.home` entity
- Lights-on and open-door counts that automatically scope to the dashboard's area when one is set
- Connection chips for Home Assistant and the GlassHome Hub so you can spot an offline side at a glance
- Smooth crossfade when entering edit mode — header swaps to dashboard controls without a jarring jump
- Responsive layout that scales down cleanly to phone-sized screens; edit-mode buttons collapse to icons on mobile

### Unified Settings Shell

- Settings pages now share the same glass header and status chips as the dashboard
- Consistent navigation, spacing, and look across every settings screen

### Bug Fixes

- Uninstall failures now show plain-English messages (demo-mode block, server error, network failure) instead of leaking raw error text from the backend
- Long-pressing a widget on mobile no longer accidentally selects text inside the tile or carries that highlight into the dialog you opened
- Switching dashboards from the settings page now actually opens the dashboard you picked, and the choice survives a page reload
- Switching between dashboards no longer briefly shows widgets from the previous dashboard — fixed a race that left stale instances on screen for a frame
- First-install demo content rebuilt: three curated dashboards (Home, Bedroom, Energy) wired to the dock with correct layouts
- Home dashboard weather widget pointed at a real demo entity so it shows data out of the box

### Under the Hood

- Updated to `@glasshome/ui` 0.2.1

## 0.9.1

### Performance

- Smarter entity subscriptions — only subscribes to entities your widgets actually use, not everything
- Reduced unnecessary UI refreshes from Home Assistant heartbeat updates
- Smoother drag and slide gestures on widgets

### Bug Fixes

- Fixed area names and floor changes not updating in the UI
- Fixed a race condition that could briefly drop entity subscriptions during reconnection
- Fixed incorrect timestamp tracking for entity state changes

## 0.9.0

### Widget Auto-Update

- Automatic background updates for installed widgets — polls the hub and installs compatible new versions
- Per-widget auto-update toggle to opt individual widgets in or out
- Separate controls for official and community widgets in Settings
- Update history with recent runs and failure surfacing
- Dock badge showing available widget updates

### Widget Rollback & Safe Mode

- Config snapshots on every install, upgrade, and config change — automatic, zero setup
- One-click rollback button on widgets that fail to mount, restoring the last known-good config
- Safe Mode toggle in Settings that disables all widget loading for recovery from broken states
- Uninstall now warns when active instances exist across dashboards and offers cascade removal

### Widget Browser Improvements

- New detail dialog when browsing widgets — full description, version info, compatibility, and install status
- Per-registry error banners with retry instead of a single opaque failure
- Better error messages with 8 distinct error types in human-readable language
- "Update All" counter with accessibility support
- Yanked widget detection — amber banner on dashboard widgets that have been pulled from the hub
- Clear labels when a widget requires a newer SDK version
- Reworked community consent dialog

### Performance & Reliability

- Debounced layout saves to prevent redundant writes during rapid edits
- Stale module eviction on install/uninstall — no more phantom widgets lingering after changes
- Config migration moved out of the render path — eliminates unnecessary re-renders
- Lazy hub manifest loading in widget browser — only fetches details when you open them
- Atomic install pipeline with per-widget locking — no more race conditions during concurrent installs
- Generation counter on widget map to detect and discard stale state

### Toast & Notification Overhaul

- Fully responsive, theme-aware toast system with proper variants (success, error, warning, info)

### Security

- Hardened bundle downloads: size limits, timeout, content-type checks, SHA-256 verification
- Auth required on all user-scoped routes and background uploads
- SSRF and path traversal protections on all external requests
- CSP headers and Trusted Types for defense-in-depth
- Community widget updates gated behind explicit consent

### Bug Fixes

- Fixed SSE subscription auth — token now passed correctly
- Fixed demo reset wiping all data instead of just demo content
- Fixed stale widget map causing phantom widgets after rapid edits
- Fixed stale dialog state in widget config dialogs
- Fixed spurious dashboard save when navigating to settings
- Fixed spinner flicker across widget cards during install

## 0.9.0-beta.3

### Zod-first widget config system
- Widget config driven by Zod schemas — types, defaults, validation, and forms all derived automatically
- Auto-generated edit forms replace hand-built forms across all 15 widgets
- EntitySelector and AreaPicker now in @glasshome/ui as proper form components
- SchemaForm renders consistent forms from JSON Schema (generated from Zod)

### Toast system overhaul
- Responsive positioning: top-center on mobile, bottom-right on desktop
- Theme-aware: follows dark/light mode
- Proper variants: toast.success(), toast.error(), toast.loading(), toast.info()
- Dock-aware offset so toasts don't overlap navigation

### UX improvements
- Bottom sheet swipe-to-close on mobile
- Widget browser blocks incompatible widgets ("Requires newer dashboard")
- SDK version shown in settings footer
- Fixed spurious "Main dashboard updated" toast on settings navigation
- Fixed text selection on widget long-press

### Widget CLI
- `bun widget publish --name <widget> --bump <patch|minor|major>` for non-interactive publishing

## 0.8.2

### Bug Fixes

- Fix authentication failing when accessing the dashboard via local network IPs outside the 192.168.x range (e.g. 10.x.x.x, 172.x.x.x)

## 0.8.0-beta.8

- Fixed database migration not completing (missing statement breakpoints in SQLite)
- Fixed HA connection lost after update (auto-create anonymous session for unauthenticated requests)
- Fixed widget install/uninstall ON CONFLICT error

## 0.8.0-beta.7

- Upgraded to Vite 8 (Rolldown bundler) — ~3x faster builds
- Migrated from TanStack Router to @solidjs/router
- Fixed vendor chunk generation — pre-built separately to eliminate bundler-dependent fragility
- Removed per-user widget installs — installed widgets are now instance-wide
- Fixed migration journal timestamps causing skipped migrations
- Fixed widget CLI registration failing with FK constraint errors
- Replaced lucide-solid with iconify-icon for dev server compatibility

## 0.8.0-beta.6

- Fixed widgets failing to load in production (shared dependency exports were tree-shaken from vendor chunks)

## 0.8.0-beta.4

- Redesigned setup wizard: single-screen flow replaces 5-step wizard
- Fixed setup redirect loop for anonymous users
- Fixed device pairing (join flow) with signed session cookies
- Removed default user seeding; per-user config created on sign-in
- Auto-create default dashboard on user creation

## 0.8.0-beta.1

First edge release. This channel receives early builds for testing before they ship to stable.
