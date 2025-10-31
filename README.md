# Quotegen Docker Project

API Flask renvoyant des citations aléatoires depuis `quotes.txt`, containerisée avec Docker.  

---

## Build et exécution

1. Supprimer un ancien conteneur :  
```bash
docker rm -f quotegen
```

2. Construire l’image :
```bash
docker build -t quotegen:1.1.0 .
```

3. Lancer le conteneur avec volume :
```bash
docker run -d -p 5000:5000 \
-v "C:/Users/robin/workspace/docker-basic/data/quotes.txt:/app/data/quotes.txt:ro" \
--name quotegen quotegen:1.1.0
```
4. Tester l’API :
```bash
curl http://localhost:5000/quote
```
![Résultat API](resultat.png)
