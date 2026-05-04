# FUZZY TOPSIS

**Fuzzy TOPSIS** is a multi-criteria decision-making (MCDM) method used to determine the best alternative among a set of options by considering multiple criteria and their relative importance under fuzzy conditions.

This project provides an interactive implementation of the Fuzzy TOPSIS method for educational, research, and practical decision-making purposes.

## Application PFA: AHP + TOPSIS pour réseaux IoT

Une application Python/Streamlit complète a été ajoutée pour le sujet:
**Prise de Décision Multi-Critères pour le Choix Optimal d’un Réseau Sans-fil pour les Applications de l’IoT**.

Elle compare par défaut `Wi-Fi`, `ZigBee`, `LoRaWAN` et `NB-IoT` selon:

* consommation d’énergie,
* portée,
* débit,
* latence.

La démarche suit les documents fournis:

1. formulation du problème,
2. sélection des critères et alternatives,
3. matrice de comparaison par paire AHP,
4. calcul des poids et du ratio de cohérence `CR`,
5. normalisation TOPSIS,
6. matrice pondérée,
7. solutions idéales positive/négative,
8. distances, coefficient de proximité et classement final,
9. visualisation et export CSV/PDF.

### Lancement

```powershell
py -m pip install -r requirements-python.txt
py -m streamlit run streamlit_app.py
```

---

## 🎓 Academic Validation

This web application has been **tested and used in a university abroad** for studying and research work with students in **India**.
It has been applied as a practical tool for understanding multi-criteria decision-making methods and fuzzy logic in academic environments.

---

## ✨ Features

* ✍️ **Flexible Input Configuration**

  * Define any number of alternatives
  * Configure multiple criteria
  * Add multiple experts
  * Customize linguistic terms and their fuzzy values

* 📊 **Interactive Decision Process**

  * Input expert estimations
  * Automatic fuzzy aggregation
  * Distance calculation to ideal solutions
  * Final ranking of alternatives

* 💾 **Sample Dataset Included**

  * Demonstrates how the FUZZY TOPSIS method works
  * Helps users quickly understand the workflow

---

## 🚀 Demo

Try the live demo here:

👉 [https://silver-kataifi-7779aa.netlify.app/](https://silver-kataifi-7779aa.netlify.app/)

---

## 📸 Screenshots

### Get Started

![example1](https://github.com/serhiidankovych/fuzzy-topsis/assets/90717067/e3c9001f-4eb5-427f-b21d-734c9f22af5b)
![image](https://github.com/user-attachments/assets/54a3a6d7-335e-44c3-9a6d-38949c1f7656)
![image](https://github.com/user-attachments/assets/d96a9082-7e21-4ea6-8e9b-8914bd7787ef)
![image](https://github.com/user-attachments/assets/82a80bf1-f027-4bed-ac43-f864bcd60f35)
![image](https://github.com/user-attachments/assets/8c6a3148-0c83-427b-8f19-dff23d8b0601)
![image](https://github.com/user-attachments/assets/e8cf2e1c-f345-429c-b315-457f83ee1ac4)
![image](https://github.com/user-attachments/assets/80972f6d-b057-49da-9ff4-e4af4e398050)

---

## 👥 Experts’ Estimations

![example2](https://github.com/serhiidankovych/fuzzy-topsis/assets/90717067/e4d6b7b3-0422-440b-99fe-cabfe471d48c)

---

## 📈 Results

![example3](https://github.com/serhiidankovych/fuzzy-topsis/assets/90717067/2ee9b858-ae7c-4f81-a050-0539d3f51754)

---

## 🤝 Contributing

Contributions are welcome!
If you have ideas for improvements, bug fixes, or new features, feel free to submit a pull request!

Let’s improve decision-making together 🚀

---

## 📄 License

This project is licensed under the MIT License — see the `LICENSE` file for details.
