# Physics 1st Year Projects

This repository showcases code and reports created for first-year physics projects. It includes Python programs for data analysis and visualization, as well as LaTeX reports documenting experimental findings.

---

## Programmes

- **Correlation-Grapher**: A Python script designed to explore the correlation between different measurements in an inertia experiment. It calculates and visualizes the correlation matrix for various physical quantities.
- **Capacitance-Grapher**: A Python script for graphing exponential functions to analyze the charging and discharging of capacitors. It includes support for linear corrections and comparisons between different resistor-capacitor circuits.

---

## Reports

The `Reports` directory contains detailed LaTeX reports for various experiments conducted during the first year. Each report includes a `main.tex` file for the report content, a `references.bib` file for citations, and an `images` folder for figures and diagrams (if applicable).

### List of Reports:

1. **Report 1**: 
   - Focus: Analysis of pendulum motion to determine the acceleration due to gravity.
   - Files: `main.tex`, `references.bib`

2. **Report 2**: 
   - Focus: Exploration of Hooke's Law and the relationship between force and displacement in springs.
   - Files: `main.tex`, `references.bib`, `images/`

3. **Report 3**: 
   - Focus: Study of projectile motion to calculate initial velocity and range.
   - Files: `main.tex`, `references.bib`, `images/`

4. **Report 4**: 
   - Focus: Investigation of thermal conductivity in different materials.
   - Files: `main.tex`, `references.bib`, `images/`

5. **Report 5**: 
   - Focus: Measurement of the speed of sound in air using resonance tubes.
   - Files: `main.tex`, `references.bib`, `images/`

6. **Report 6**: 
   - Focus: Determination of the refractive index of glass using Snell's Law.
   - Files: `main.tex`, `references.bib`, `images/`

7. **Report 7**: 
   - Focus: Analysis of simple harmonic motion in a mass-spring system.
   - Files: `main.tex`, `references.bib`, `images/`

8. **Report 8**: 
   - Focus: Investigation of the photoelectric effect and determination of Planck's constant.
   - Files: `main.tex`, `references.bib`, `images/`

9. **Report 9**: 
   - Focus: Measurement of the charge-to-mass ratio of the electron using a fine beam tube.
   - Files: `main.tex`, `references.bib`, `images/`

10. **Report 10**: 
    - Focus: Study of the charging and discharging of capacitors in RC circuits.
    - Files: `main.tex`, `references.bib`, `images/`

11. **Report 11**: 
    - Focus: Investigation of the Doppler effect using sound waves.
    - Files: `main.tex`, `references.bib`, `images/`

12. **Report 12**: 
    - Focus: Determination of the moment of inertia of a rotating system.
    - Files: `main.tex`, `references.bib`, `images/`

---

## License

This project is licensed under the GNU General Public License v3.0. See the [LICENSE](LICENSE) file for details.

---

## How to Use

1. **Run the Python Programs**:
   - Navigate to the `Programmes` directory.
   - Use Python 3 to execute the scripts:
     ```bash
     python Correlation-Grapher.py
     python Capacitance-Grapher.py
     ```

2. **Compile the Reports**:
   - Navigate to the desired report folder in the `Reports` directory.
   - Use a LaTeX editor (e.g., Overleaf, TeXShop) or the command line to compile the `main.tex` file:
     ```bash
     pdflatex main.tex
     ```

---

## Author

**Ian Cullinane**  
First-year physics student exploring the intersection of programming and experimental physics.

---

## Acknowledgments

- Thanks to the Free Software Foundation for the GNU General Public License.
- Special thanks to professors, mentors, and peers who provided guidance during these experiments.

---

## Notes

- `.gitignore` is configured to ignore all `.csv` files.
- The repository includes LaTeX reports and Python scripts, so ensure you have the necessary tools installed (e.g., Python 3, LaTeX distribution).