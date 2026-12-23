# CarbonKivy

[![PyPI version](https://img.shields.io/pypi/v/carbonkivy.svg?color=blueviolet&logo=pypi&logoColor=white)](https://pypi.org/project/carbonkivy)
[![Supported Python versions](https://img.shields.io/pypi/pyversions/carbonkivy.svg?color=yellow&logo=python&logoColor=ffd43b)](#Installation)
![Downloads](https://static.pepy.tech/badge/carbonkivy)
[![Code style: Black](https://img.shields.io/badge/code%20style-black-000000.svg?color=purple)](https://github.com/psf/black)

[![GitHub stars](https://img.shields.io/github/stars/CarbonKivy/CarbonKivy)](https://github.com/CarbonKivy/CarbonKivy/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/CarbonKivy/CarbonKivy)](https://github.com/CarbonKivy/CarbonKivy/network)
[![GitHub repo size](https://img.shields.io/github/repo-size/CarbonKivy/CarbonKivy?color=red&logo=github&logoColor=white)](https://github.com/CarbonKivy/CarbonKivy)
[![GitHub issues](https://img.shields.io/github/issues/CarbonKivy/CarbonKivy?color=blueviolet&logo=github&logoColor=white)](https://github.com/CarbonKivy/CarbonKivy/issues)

## Overview
<p><img src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/carbonkivy_logo256.png" height="180" align="right" padding="11"/></p>

CarbonKivy is a Python library that integrates IBM's [Carbon Design System](https://www.carbondesignsystem.com/) with the Kivy framework. It provides a modern, accessible, and user-friendly UI toolkit inspired by Carbon’s design principles, enabling developers to create consistent and visually appealing applications in Kivy.

Designed with both creativity and performance in mind, CarbonKivy empowers developers to build stunning, feature-rich applications with ease. Whether you’re a seasoned developer or just starting with Kivy, this framework provides the tools and resources to bring your ideas to life.

## Community and Support
[![OpenCollective](https://img.shields.io/opencollective/all/CarbonKivy?style=for-the-badge&label=Support%20CarbonKivy&logo=opencollective&color=blue)](https://opencollective.com/CarbonKivy)
[![Discord](https://img.shields.io/discord/566880874789076992?style=for-the-badge&color=7289da&logo=discord&logoColor=7289da)](https://discord.gg/jxZ5xr3pUt)
[![Reddit](https://img.shields.io/static/v1?label=reddit&message=CarbonKivy&style=for-the-badge&color=orangered&logo=reddit&logoColor=orangered)](https://reddit.com/r/CarbonKivy)
[![GitHub Discussions](https://img.shields.io/static/v1?label=GitHub%20Discussions&message=ask%20questions&style=for-the-badge&color=blueviolet&logo=github&logoColor=white)](https://github.com/CarbonKivy/CarbonKivy/discussions)

[![YouTube CarbonKivy](https://img.shields.io/static/v1?label=Youtube&message=CarbonKivy&color=blue&logo=youtube&logoColor=ff0000)](https://youtube.com/@CarbonKivy)

Join the CarbonKivy community to get support, share your projects, and collaborate with other developers. Here are some ways you can connect with us:

- **Discord**: Join our [CarbonKivy Community Server](https://discord.gg/jxZ5xr3pUt).
- **Reddit - CarbonKivy**: Feel free to join our [Reddit Community](https://reddit.com/r/CarbonKivy).
- **GitHub Discussions**: Participate in discussions and ask questions in the [GitHub Discussions](https://github.com/CarbonKivy/CarbonKivy/discussions) section.
- **YouTube - CarbonKivy**: Follow us on YouTube [@CarbonKivy](https://youtube.com/@CarbonKivy) for updates and announcements.

### [Documentation](https://carbonkivy.readthedocs.io/en/latest): Read the documentation.

If you encounter any issues or have questions, feel free to reach out to the community or submit an issue on GitHub.

## Showcase

<p align="center">
    <img width="800" src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/carbondesignexamples.svg" style="border-radius:1em" 
        />
</p>

- Comprehensive Carbon Design components tailored for Kivy.
- Dynamic `White`, `Gray10`, `Gray90`, and `Gray100` Carbon themes with surface layering.
- 46 runnable documentation examples plus an interactive sequential gallery launcher.
- GPU shader effects (`FrostedGlassEffect`, `GradientEffect`, `ShimmerEffect`) and responsive grids.

### Examples Gallery

Browse, filter, search, and run all 46 examples sequentially from [`examples/Examples Gallery/main.py`](examples/Examples%20Gallery/main.py):

```bash
python "examples/Examples Gallery/main.py"
```

<p align="center">
  <a href="examples/Examples%20Gallery/main.py">
    <img src="assets/examples/examples_gallery.png" width="840" alt="CarbonKivy Examples Gallery" />
  </a>
</p>

### Selected Examples

Explore all 46 examples inside [`examples/`](examples) (or launch `Examples Gallery` above):

<table>
  <tr>
    <td align="center" width="33%">
      <a href="examples/Tabs/main.py">
        <img src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/tab/tabs.png" alt="Tabs" /><br/>
        <b>Tabs</b>
      </a><br/>
      <sub>Scrollable CTabHeader switching CTabManager views</sub>
    </td>
    <td align="center" width="33%">
      <a href="examples/FrostedGlass/main.py">
        <img src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/effects/frosted_glass.png" alt="Frosted Glass" /><br/>
        <b>Frosted Glass</b>
      </a><br/>
      <sub>Real-time FBO golden-angle spiral blur glassmorphism</sub>
    </td>
    <td align="center" width="33%">
      <a href="examples/GradientEffect/main.py">
        <img src="assets/examples/gradienteffect.png" alt="Gradient Effect" /><br/>
        <b>Gradient</b>
      </a><br/>
      <sub>Animated GLSL linear wave and radial Carbon gradients</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="examples/Floating%20Pill/main.py">
        <img src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/gif/patterns/navigation_pill.gif" width="220" alt="Floating Pill" /><br/>
        <b>Floating Pill</b>
      </a><br/>
      <sub>Elevated rounded FloatingToolbar switching screens</sub>
    </td>
    <td align="center" width="33%">
      <a href="examples/Toggle/main.py">
        <img src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/toggle/toggle-overview.png" alt="Toggle" /><br/>
        <b>Toggle</b>
      </a><br/>
      <sub>Large and Small CToggle controls with live theme switch</sub>
    </td>
    <td align="center" width="33%">
      <a href="examples/Buttons/main.py">
        <img src="https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/button/carbondesignbuttons.png" alt="Buttons" /><br/>
        <b>Buttons</b>
      </a><br/>
      <sub>Primary, Secondary, Tertiary, Ghost &amp; Danger variants</sub>
    </td>
  </tr>
</table>

> See [`examples/`](examples) for all 46 examples, including `DeclarativeBehavior`, `Pill Search Bar`, `Filter Toolbar`, `Tabbed Modal`, `Responsive Grid`, `UI Shell Header`, and `kaki`-powered [`HotReloading`](examples/HotReloading/main.py).

### Demo application **[Carbonify](https://github.com/CarbonKivy/Carbonify)**

![Carbonify](https://raw.githubusercontent.com/CarbonKivy/Carbonify/master/assets/images/carbonify.jpg)

## Installation
- Install CarbonKivy using pip:

    ```bash
    pip install carbonkivy
    ```

- Install development version using pip `(requires git installation)`:

    ```bash
    pip install git+https://github.com/CarbonKivy/CarbonKivy.git@master
    ```

    **OR**

    ```bash
    pip install https://github.com/CarbonKivy/CarbonKivy/archive/master.zip
    ```

## Requirements
- **Python**>=3.11

- kivy>=2.3.0,<3.0.0

- pygments

## Build Instructions

![carbondesignexamples](https://raw.githubusercontent.com/CarbonKivy/CarbonKivy-docs/master/docs/source/_static/images/carbon1.png)

Refer the documentation page for Build Instructions for different platforms.

[Build Instructions - CarbonKivy docs](https://carbonkivy.readthedocs.io/en/latest/build_instructions/)

## Financial Contribution
CarbonKivy is maintained in the open under the MIT License. Sponsorship helps fund weekly maintenance, cross-platform testing (Desktop & Android), bug fixes, new Carbon components, and up-to-date documentation.

- [GitHub Sponsors - CarbonKivy](https://github.com/sponsors/CarbonKivy)
- [Open Collective - CarbonKivy](https://opencollective.com/CarbonKivy)
- [PayPal - Kartavya Shukla](https://paypal.me/KARTAVYASHUKLA)

### Sponsorship Tiers

| Tier | Amount | Perks |
| :--- | :--- | :--- |
| **Supporter** | `$5 / mo` | Support ongoing maintenance + listed in README supporters |
| **Builder** | `$20 / mo` | Priority issue triage, Discord supporter role & roadmap votes |
| **Bronze Sponsor** | `$100 / mo` | Logo in `README.md` & docs + priority bug fixes |
| **Company Partner** | `$250+ / mo` | Prominent logo placement + direct integration guidance |

*Need a custom Kivy desktop or Android app built with CarbonKivy? Contact [novfensec@protonmail.com](mailto:novfensec@protonmail.com) for consulting or sponsored widget development.*

## Code Contributions
We welcome contributions from the community! If you're interested in contributing to CarbonKivy or its documentation, please read our [Contributing Guidelines](https://github.com/CarbonKivy/CarbonKivy/blob/master/CONTRIBUTING.md).

You can contribute by:

- Reporting bugs or suggesting features in the [Issues](https://github.com/CarbonKivy/CarbonKivy/issues) section.
- Submitting pull requests to improve the documentation or the package.
- Helping with translations or writing new guides.

For more detailed instructions, please visit our [Contributing](https://github.com/CarbonKivy/CarbonKivy/blob/master/CONTRIBUTING.md) page.

## Acknowledgements
[Kivy](https://github.com/kivy)

[KivyMD](https://github.com/kivymd) - **`Inspiration of this project`**

## License
CarbonKivy is released under the [MIT License](https://github.com/CarbonKivy/CarbonKivy/blob/master/LICENSE). You're free to use, modify, and distribute this software as long as you adhere to the terms of the license.

## Contact
For any inquiries, please contact us at [novfensec@protonmail.com](mailto:novfensec@protonmail.com).
