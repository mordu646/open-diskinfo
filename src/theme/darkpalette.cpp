// SPDX-FileCopyrightText: 2026 PacmanicS
// SPDX-License-Identifier: GPL-3.0-or-later

#include "darkpalette.h"

#include <QColor>
#include <Qt>

namespace ThemePalette
{

QPalette darkPalette(
    const QPalette &systemPalette
)
{
    QPalette palette = systemPalette;

    palette.setColor(
        QPalette::Window,
        QColor(45, 45, 45)
    );

    palette.setColor(
        QPalette::WindowText,
        QColor(235, 235, 235)
    );

    palette.setColor(
        QPalette::Base,
        QColor(30, 30, 30)
    );

    palette.setColor(
        QPalette::AlternateBase,
        QColor(38, 38, 38)
    );

    palette.setColor(
        QPalette::Text,
        QColor(235, 235, 235)
    );

    palette.setColor(
        QPalette::Button,
        QColor(45, 45, 45)
    );

    palette.setColor(
        QPalette::ButtonText,
        QColor(235, 235, 235)
    );

    palette.setColor(
        QPalette::Highlight,
        QColor(42, 130, 218)
    );

    palette.setColor(
        QPalette::HighlightedText,
        Qt::white
    );

    palette.setColor(
        QPalette::Disabled,
        QPalette::Text,
        QColor(120, 120, 120)
    );

    palette.setColor(
        QPalette::Disabled,
        QPalette::ButtonText,
        QColor(120, 120, 120)
    );

    return palette;
}

}
