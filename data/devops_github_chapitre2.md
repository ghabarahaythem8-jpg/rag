# Git et GitHub en pratique — DevOps, UPES (Chapitre 2)


Exercice 1 — Configurer son identité (niveau 1 · Bases)
Contexte : Premier jour sur un poste neuf. Git signe chaque commit avec un nom et un e-mail : sans cela, vos contributions sont mal attribuées sur GitHub.

Exercice 1 — Configurer son identité (niveau 1 · Bases)
Commandes de référence :
- `git config --global user.name "Nom"` : --global écrit dans ~/.gitconfig (tous vos dépôts). user.name est la clé, la valeur entre guillemets est l’auteur des commits.
- `git config --global --list` : Affiche toutes les clés globales actives.

Exercice 1 — Configurer son identité (niveau 1 · Bases)
Étape 1 : Définissez votre nom global : « Sami Trabelsi ».
Commande : `git config --global user.name "Sami Trabelsi"`
Indice : git config --global user.name …

Exercice 1 — Configurer son identité (niveau 1 · Bases)
Étape 2 : Définissez votre e-mail : sami.trabelsi@upes.tn.
Commande : `git config --global user.email sami.trabelsi@upes.tn`
Indice : Même clé, mais user.email.

Exercice 1 — Configurer son identité (niveau 1 · Bases)
Étape 3 : Fixez main comme nom de branche par défaut des nouveaux dépôts.
Commande : `git config --global init.defaultBranch main`
Indice : Clé : init.defaultBranch

Exercice 1 — Configurer son identité (niveau 1 · Bases)
Étape 4 : Vérifiez votre configuration globale.
Commande : `git config --global --list`
Indice : Option --list
Résultat affiché : user.name=Sami Trabelsi
user.email=sami.trabelsi@upes.tn
init.defaultbranch=main

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Contexte : Vous démarrez un micro-service Python. Créez le dépôt et versionnez votre premier fichier. Cycle de base : modifier, git add, git commit.

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Commandes de référence :
- `git init` : Crée le dossier caché .git, la base de données du dépôt.
- `git add app.py` : Place le fichier dans la zone de staging (index) : ce qui fera partie du prochain commit.
- `git commit -m "message"` : Enregistre un instantané. Le message explique le pourquoi (convention : feat:, fix:, docs:…).
- `git log --oneline` : Historique compact : hash court + message.

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Étape 1 : Initialisez un dépôt Git dans le dossier courant.
Commande : `git init`
Indice : Une commande de deux mots.
Résultat affiché : Initialized empty Git repository in /home/etu/api/.git/

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Étape 2 : Créez app.py contenant print('ok') avec echo et une redirection >.
Commande : `echo "print('ok')" > app.py`
Indice : echo "…" > fichier

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Étape 3 : Affichez l’état du dépôt.
Commande : `git status`
Indice : git st…
Résultat affiché : On branch main

Untracked files:
  app.py

nothing added to commit but untracked files present

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Étape 4 : Ajoutez app.py au staging.
Commande : `git add app.py`
Indice : git add <fichier>

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Étape 5 : Commitez avec le message « feat: premier endpoint ».
Commande : `git commit -m "feat: premier endpoint"`
Indice : git commit -m "…"
Résultat affiché : [main 3f2a9c1] feat: premier endpoint
 1 file changed, 1 insertion(+)
 create mode 100644 app.py

Exercice 2 — Premier dépôt, premier commit (niveau 1 · Bases)
Étape 6 : Affichez l’historique, un commit par ligne.
Commande : `git log --oneline`
Indice : Option --oneline
Résultat affiché : 3f2a9c1 (HEAD -> main) feat: premier endpoint

Exercice 3 — Inspecter et annuler en local (niveau 1 · Bases)
Contexte : Vous avez modifié app.py et laissé une ligne de debug qui affiche un secret. Corrigez avant que cela ne parte sur GitHub.

Exercice 3 — Inspecter et annuler en local (niveau 1 · Bases)
Commandes de référence :
- `git diff` : Modifications du répertoire de travail non encore stagées.
- `git restore app.py` : Annule les modifications non commitées du fichier (irréversible).
- `git restore --staged f` : Retire un fichier du staging sans perdre vos modifications.
- `git commit --amend -m "…"` : Réécrit le dernier commit (uniquement s’il n’est pas encore poussé).

Exercice 3 — Inspecter et annuler en local (niveau 1 · Bases)
Étape 1 : Affichez les modifications non stagées.
Commande : `git diff`
Indice : Deux mots.
Résultat affiché : diff --git a/app.py b/app.py
+print("DEBUG", secret)

Exercice 3 — Inspecter et annuler en local (niveau 1 · Bases)
Étape 2 : Annulez ces modifications en restaurant app.py depuis le dernier commit.
Commande : `git restore app.py`
Indice : git restore <fichier>

Exercice 3 — Inspecter et annuler en local (niveau 1 · Bases)
Étape 3 : config.py a été stagé par erreur : retirez-le du staging sans perdre son contenu.
Commande : `git restore --staged config.py`
Indice : git restore avec --staged

Exercice 3 — Inspecter et annuler en local (niveau 1 · Bases)
Étape 4 : Le dernier commit a un mauvais message : remplacez-le par « fix: corrige le timeout ».
Commande : `git commit --amend -m "fix: corrige le timeout"`
Indice : git commit --amend …
Résultat affiché : [main 8b1e7d2] fix: corrige le timeout

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Contexte : Le dépôt devops-api de l’équipe est sur GitHub. Vous devez ajouter la fonctionnalité login sans toucher à main.

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Commandes de référence :
- `git clone <url>` : Copie le dépôt avec tout l’historique et configure le distant « origin ».
- `git switch -c feature/login` : Crée la branche et bascule dessus (équivalent : git checkout -b).
- `git push -u origin feature/login` : Publie la branche ; -u mémorise le suivi pour les prochains git push / git pull.

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Étape 1 : Clonez https://github.com/upes/devops-api.git
Commande : `git clone https://github.com/upes/devops-api.git`
Indice : git clone <url>
Résultat affiché : Cloning into 'devops-api'...
Receiving objects: 100% (128/128), done.

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Étape 2 : Entrez dans le dossier cloné.
Commande : `cd devops-api`
Indice : cd …

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Étape 3 : Créez et basculez sur la branche feature/login.
Commande : `git switch -c feature/login`
Indice : git switch -c
Résultat affiché : Switched to a new branch 'feature/login'

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Étape 4 : Après modification de auth.py, commitez tous les fichiers suivis en une commande, message « feat: route /login ».
Commande : `git commit -am "feat: route /login"`
Indice : Combinez -a et -m.
Résultat affiché : [feature/login 5d0c4aa] feat: route /login
 2 files changed, 24 insertions(+)

Exercice 4 — Cloner et créer une branche (niveau 2 · Branches et distant)
Étape 5 : Publiez la branche et mémorisez le suivi.
Commande : `git push -u origin feature/login`
Indice : Option -u
Résultat affiché : To github.com:upes/devops-api.git
 * [new branch]  feature/login -> feature/login
branch 'feature/login' set up to track 'origin/feature/login'.

Exercice 5 — Synchroniser avec le distant (niveau 2 · Branches et distant)
Contexte : Un collègue a poussé sur main pendant que vous travailliez. Vous devez d’abord voir, puis intégrer ses changements.

Exercice 5 — Synchroniser avec le distant (niveau 2 · Branches et distant)
Commandes de référence :
- `git remote -v` : Liste les dépôts distants et leurs URL.
- `git fetch origin` : Télécharge les nouveautés sans toucher à votre travail.
- `git pull --rebase origin main` : = fetch + rebase : rejoue vos commits au-dessus de main, historique linéaire.

Exercice 5 — Synchroniser avec le distant (niveau 2 · Branches et distant)
Étape 1 : Listez les dépôts distants avec leurs URL.
Commande : `git remote -v`
Indice : Option -v
Résultat affiché : origin  https://github.com/upes/devops-api.git (fetch)
origin  https://github.com/upes/devops-api.git (push)

Exercice 5 — Synchroniser avec le distant (niveau 2 · Branches et distant)
Étape 2 : Téléchargez les nouveautés d’origin sans rien fusionner.
Commande : `git fetch origin`
Indice : git fetch …
Résultat affiché : From github.com:upes/devops-api
   a1b2c3d..e4f5a6b  main -> origin/main

Exercice 5 — Synchroniser avec le distant (niveau 2 · Branches et distant)
Étape 3 : Affichez (une ligne par commit) ce qui est sur origin/main mais pas sur votre main locale.
Commande : `git log --oneline main..origin/main`
Indice : Syntaxe a..b
Résultat affiché : e4f5a6b fix: corrige le healthcheck

Exercice 5 — Synchroniser avec le distant (niveau 2 · Branches et distant)
Étape 4 : Intégrez main distant en rejouant vos commits par-dessus.
Commande : `git pull --rebase origin main`
Indice : pull + --rebase
Résultat affiché : Successfully rebased and updated refs/heads/feature/login.

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Contexte : Votre fonctionnalité est validée. Fusionnez-la dans main avec un commit de merge explicite, puis supprimez la branche.

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Commandes de référence :
- `git merge --no-ff feature/login` : --no-ff force un commit de fusion (sinon fast-forward : pas de trace de la branche).
- `git branch -d feature/login` : Supprime la branche locale (refuse si non fusionnée).
- `git push origin --delete feature/login` : Supprime la branche sur GitHub.

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Étape 1 : Revenez sur main.
Commande : `git switch main`
Indice : git switch …
Résultat affiché : Switched to branch 'main'

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Étape 2 : Fusionnez feature/login en gardant un commit de merge.
Commande : `git merge --no-ff feature/login`
Indice : Option --no-ff
Résultat affiché : Merge made by the 'ort' strategy.
 2 files changed, 24 insertions(+)

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Étape 3 : Publiez main.
Commande : `git push origin main`
Indice : Pas de -u nécessaire.
Résultat affiché : To github.com:upes/devops-api.git
   e4f5a6b..77c1d09  main -> main

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Étape 4 : Supprimez la branche locale.
Commande : `git branch -d feature/login`
Indice : git branch -d
Résultat affiché : Deleted branch feature/login (was 5d0c4aa).

Exercice 6 — Fusionner et nettoyer (niveau 2 · Branches et distant)
Étape 5 : Supprimez-la aussi sur GitHub.
Commande : `git push origin --delete feature/login`
Indice : --delete
Résultat affiché :  - [deleted]  feature/login

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Contexte : Contribution open source : vous avez forké le projet et cloné votre fork (origin). Gardez-le à jour avec le dépôt d’origine, nommé upstream.

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Commandes de référence :
- `git remote add upstream <url>` : Déclare un second distant pointant vers le dépôt officiel.
- `git rebase upstream/main` : Rejoue votre main par-dessus celui du projet officiel.

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Étape 1 : Ajoutez le distant upstream : https://github.com/upes/devops-api.git
Commande : `git remote add upstream https://github.com/upes/devops-api.git`
Indice : git remote add <nom> <url>

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Étape 2 : Récupérez l’historique d’upstream.
Commande : `git fetch upstream`
Indice : git fetch …
Résultat affiché : From github.com:upes/devops-api
 * [new branch]  main -> upstream/main

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Étape 3 : Basculez sur main.
Commande : `git switch main`
Résultat affiché : Switched to branch 'main'

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Étape 4 : Alignez votre main sur upstream/main.
Commande : `git rebase upstream/main`
Indice : rebase ou merge
Résultat affiché : Successfully rebased and updated refs/heads/main.

Exercice 7 — Fork et dépôt upstream (niveau 3 · Collaboration)
Étape 5 : Poussez vers votre fork.
Commande : `git push origin main`
Résultat affiché : To github.com:sami/devops-api.git
   e4f5a6b..2a9f7c3  main -> main

Exercice 8 — Résoudre un conflit de fusion (niveau 3 · Collaboration)
Contexte : feature/db et main modifient la même ligne de config.py. Git ne peut pas décider seul : il insère les marqueurs <<<<<<<, ======= et >>>>>>> que vous devez retirer en choisissant le bon contenu.

Exercice 8 — Résoudre un conflit de fusion (niveau 3 · Collaboration)
Commandes de référence :
- `git status` : Montre « both modified » pour les fichiers en conflit.
- `git add config.py` : Après édition, marque le conflit comme résolu.
- `git merge --abort` : Annule la fusion et revient à l’état d’avant.

Exercice 8 — Résoudre un conflit de fusion (niveau 3 · Collaboration)
Étape 1 : Depuis main, fusionnez feature/db.
Commande : `git merge feature/db`
Indice : git merge …
Résultat affiché : Auto-merging config.py
CONFLICT (content): Merge conflict in config.py
Automatic merge failed; fix conflicts and then commit the result.

Exercice 8 — Résoudre un conflit de fusion (niveau 3 · Collaboration)
Étape 2 : Identifiez les fichiers en conflit.
Commande : `git status`
Résultat affiché : You have unmerged paths.
  both modified:   config.py

Exercice 8 — Résoudre un conflit de fusion (niveau 3 · Collaboration)
Étape 3 : (Vous avez édité config.py et retiré les marqueurs.) Marquez le conflit résolu.
Commande : `git add config.py`
Indice : git add <fichier>

Exercice 8 — Résoudre un conflit de fusion (niveau 3 · Collaboration)
Étape 4 : Finalisez la fusion avec le message par défaut.
Commande : `git commit --no-edit`
Indice : --no-edit
Résultat affiché : [main 9c3e2f1] Merge branch 'feature/db'

Exercice 9 — Pull Request avec gh CLI (niveau 3 · Collaboration)
Contexte : Workflow d’équipe : aucun push direct sur main. Vous passez par une Pull Request, vérifiée par la CI puis fusionnée en squash.

Exercice 9 — Pull Request avec gh CLI (niveau 3 · Collaboration)
Commandes de référence :
- `gh pr create --title "…" --body "…"` : Ouvre une PR depuis la branche courante.
- `gh pr checks 42` : État des vérifications CI de la PR n°42.
- `gh pr merge 42 --squash --delete-branch` : Fusionne en un seul commit et supprime la branche.

Exercice 9 — Pull Request avec gh CLI (niveau 3 · Collaboration)
Étape 1 : Poussez fix/timeout en mémorisant le suivi.
Commande : `git push -u origin fix/timeout`
Résultat affiché : branch 'fix/timeout' set up to track 'origin/fix/timeout'.

Exercice 9 — Pull Request avec gh CLI (niveau 3 · Collaboration)
Étape 2 : Ouvrez une PR vers main avec le titre « fix: timeout API » et un corps de votre choix.
Commande : `gh pr create --title "fix: timeout API" --body "Passe le timeout à 30s" --base main`
Indice : Options --title, --body, --base
Résultat affiché : https://github.com/upes/devops-api/pull/42

Exercice 9 — Pull Request avec gh CLI (niveau 3 · Collaboration)
Étape 3 : Consultez les vérifications de la PR 42.
Commande : `gh pr checks 42`
Indice : gh pr checks
Résultat affiché : ✓ build   1m12s
✓ tests   48s
✓ lint    9s

Exercice 9 — Pull Request avec gh CLI (niveau 3 · Collaboration)
Étape 4 : Fusionnez la PR 42 en squash et supprimez la branche.
Commande : `gh pr merge 42 --squash --delete-branch`
Indice : Deux options
Résultat affiché : ✓ Squashed and merged pull request #42
✓ Deleted branch fix/timeout

Exercice 10 — Rebase interactif : historique propre (niveau 3 · Collaboration)
Contexte : Votre PR contient 3 commits « wip ». L’équipe exige un historique linéaire et propre. Attention : réécrire l’historique impose un push forcé, mais prudent.

Exercice 10 — Rebase interactif : historique propre (niveau 3 · Collaboration)
Commandes de référence :
- `git rebase -i HEAD~3` : Ouvre la liste des 3 derniers commits : remplacez pick par squash pour les fusionner.
- `git push --force-with-lease` : Force le push, mais refuse si quelqu’un d’autre a poussé entre-temps (plus sûr que --force).

Exercice 10 — Rebase interactif : historique propre (niveau 3 · Collaboration)
Étape 1 : Lancez un rebase interactif sur les 3 derniers commits.
Commande : `git rebase -i HEAD~3`
Indice : -i et HEAD~3
Résultat affiché : (éditeur) pick → squash sur les 2 derniers, enregistrez
Successfully rebased and updated refs/heads/fix/timeout.

Exercice 10 — Rebase interactif : historique propre (niveau 3 · Collaboration)
Étape 2 : Récupérez les nouveautés d’origine.
Commande : `git fetch origin`
Résultat affiché : From github.com:upes/devops-api
   e4f5a6b..a77d3e1  main -> origin/main

Exercice 10 — Rebase interactif : historique propre (niveau 3 · Collaboration)
Étape 3 : Rejouez votre branche sur origin/main.
Commande : `git rebase origin/main`
Résultat affiché : Successfully rebased and updated refs/heads/fix/timeout.

Exercice 10 — Rebase interactif : historique propre (niveau 3 · Collaboration)
Étape 4 : Publiez l’historique réécrit de façon sûre (pas de --force simple).
Commande : `git push --force-with-lease`
Indice : --force-with-lease
Résultat affiché : + 5d0c4aa...c91b2e4 fix/timeout -> fix/timeout (forced update)

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Contexte : En pleine fonctionnalité, la production renvoie des erreurs 500. Mettez votre travail de côté, corrigez vite, puis reprenez.

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Commandes de référence :
- `git stash push -m "wip"` : Range les modifications non commitées dans une pile, répertoire propre.
- `git cherry-pick <hash>` : Applique un commit précis d’une autre branche.
- `git stash pop` : Réapplique le dernier stash et le supprime de la pile.

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Étape 1 : Mettez votre travail en cours de côté avec le message « wip login ».
Commande : `git stash push -m "wip login"`
Indice : git stash push -m
Résultat affiché : Saved working directory and index state On feature/login: wip login

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Étape 2 : Créez hotfix/prod-500 depuis main.
Commande : `git switch -c hotfix/prod-500 main`
Indice : Créez à partir de main.
Résultat affiché : Switched to a new branch 'hotfix/prod-500'

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Étape 3 : Le correctif existe déjà dans le commit a1b2c3d (autre branche) : appliquez-le ici.
Commande : `git cherry-pick a1b2c3d`
Indice : git cherry-pick <hash>
Résultat affiché : [hotfix/prod-500 7e9d0b4] fix: protège le pool de connexions
 1 file changed, 3 insertions(+)

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Étape 4 : Hotfix poussé. Retournez sur feature/login.
Commande : `git switch feature/login`
Résultat affiché : Switched to branch 'feature/login'

Exercice 11 — Urgence : stash et hotfix (niveau 4 · Avancé)
Étape 5 : Récupérez votre travail mis de côté.
Commande : `git stash pop`
Résultat affiché : On branch feature/login
Changes not staged for commit: auth.py
Dropped refs/stash@{0}

Exercice 12 — Annuler en production (niveau 4 · Avancé)
Contexte : Le commit 4c8e1aa, déjà fusionné sur main, casse la prod. L’historique est partagé : on n’y réécrit rien, on ajoute un commit inverse. Puis une erreur locale : retrouver un commit perdu grâce au reflog.

Exercice 12 — Annuler en production (niveau 4 · Avancé)
Commandes de référence :
- `git revert <hash>` : Crée un nouveau commit qui annule l’effet du commit visé (sûr sur historique partagé).
- `git reflog` : Journal local des déplacements de HEAD : filet de sécurité après un reset.
- `git reset --hard <réf>` : Replace HEAD, l’index et les fichiers sur une référence (destructif en local).

Exercice 12 — Annuler en production (niveau 4 · Avancé)
Étape 1 : Annulez le commit 4c8e1aa sans réécrire l’historique.
Commande : `git revert 4c8e1aa`
Indice : git revert
Résultat affiché : [main d41f2c7] Revert "feat: cache agressif"
 1 file changed, 8 deletions(-)

Exercice 12 — Annuler en production (niveau 4 · Avancé)
Étape 2 : Vous avez lancé git reset --hard HEAD~2 par erreur : affichez le journal de HEAD.
Commande : `git reflog`
Résultat affiché : d41f2c7 HEAD@{0}: reset: moving to HEAD~2
9ab3e10 HEAD@{1}: commit: feat: export CSV
6f0a8c2 HEAD@{2}: commit: feat: filtre

Exercice 12 — Annuler en production (niveau 4 · Avancé)
Étape 3 : Revenez à l’état d’avant l’erreur (HEAD@{1}).
Commande : `git reset --hard HEAD@{1}`
Indice : reset --hard + référence du reflog
Résultat affiché : HEAD is now at 9ab3e10 feat: export CSV

Exercice 13 — Releases et tags versionnés (niveau 4 · Avancé)
Contexte : La version 1.0.0 est prête. Marquez-la avec un tag annoté (SemVer) et publiez une release GitHub avec notes automatiques.

Exercice 13 — Releases et tags versionnés (niveau 4 · Avancé)
Commandes de référence :
- `git tag -a v1.0.0 -m "…"` : Tag annoté : contient auteur, date et message (préférable aux tags légers pour les releases).
- `git push origin v1.0.0` : Les tags ne sont pas poussés par défaut.
- `gh release create v1.0.0 --generate-notes` : Crée la release à partir du tag et génère le changelog.

Exercice 13 — Releases et tags versionnés (niveau 4 · Avancé)
Étape 1 : Créez le tag annoté v1.0.0 avec le message « Première version stable ».
Commande : `git tag -a v1.0.0 -m "Première version stable"`
Indice : -a et -m

Exercice 13 — Releases et tags versionnés (niveau 4 · Avancé)
Étape 2 : Poussez uniquement ce tag.
Commande : `git push origin v1.0.0`
Résultat affiché : To github.com:upes/devops-api.git
 * [new tag]  v1.0.0 -> v1.0.0

Exercice 13 — Releases et tags versionnés (niveau 4 · Avancé)
Étape 3 : Publiez la release GitHub avec notes générées.
Commande : `gh release create v1.0.0 --generate-notes`
Indice : --generate-notes
Résultat affiché : https://github.com/upes/devops-api/releases/tag/v1.0.0

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Contexte : Automatisez les tests à chaque push. Le workflow se place dans .github/workflows/ci.yml :
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt && pytest

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Commandes de référence :
- `mkdir -p .github/workflows` : Crée le dossier (et les parents) lu par GitHub Actions.
- `gh run list` : Liste les derniers runs de workflows.
- `gh run view --log-failed` : Affiche seulement les logs des étapes en échec.

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Étape 1 : Créez le dossier des workflows.
Commande : `mkdir -p .github/workflows`
Indice : mkdir -p

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Étape 2 : (ci.yml écrit.) Ajoutez-le au staging.
Commande : `git add .github/workflows/ci.yml`

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Étape 3 : Commitez avec « ci: ajoute pipeline de tests ».
Commande : `git commit -m "ci: ajoute pipeline de tests"`
Résultat affiché : [main b3a90d4] ci: ajoute pipeline de tests

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Étape 4 : Poussez pour déclencher le workflow.
Commande : `git push origin main`
Résultat affiché : To github.com:upes/devops-api.git
   77c1d09..b3a90d4  main -> main

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Étape 5 : Listez les runs récents.
Commande : `gh run list`
Indice : gh run …
Résultat affiché : X  ci: ajoute pipeline de tests  CI  main  push  1m03s

Exercice 14 — CI avec GitHub Actions (niveau 4 · Avancé)
Étape 6 : Le run a échoué : affichez uniquement les logs en échec.
Commande : `gh run view --log-failed`
Indice : --log-failed
Résultat affiché : test  Run pytest
FAILED tests/test_api.py::test_login - AssertionError

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Contexte : Scénario complet, sans aide pour les noms : ajoutez un rate-limit à l’API, passez par une PR (relue, avec main qui a bougé), fusionnez et publiez la version 1.1.0. Dépôt : https://github.com/upes/devops-api.git

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Commandes de référence :
- `Rappel` : Branche → commit → push -u → PR → fetch + rebase → push --force-with-lease → merge squash → tag annoté → push du tag.

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 1 : Clonez le dépôt.
Commande : `git clone https://github.com/upes/devops-api.git`
Résultat affiché : Cloning into 'devops-api'... done.

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 2 : Créez la branche feature/rate-limit.
Commande : `git switch -c feature/rate-limit`
Résultat affiché : Switched to a new branch 'feature/rate-limit'

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 3 : Commitez vos changements suivis : « feat: limite de débit ».
Commande : `git commit -am "feat: limite de débit"`
Résultat affiché : [feature/rate-limit 2e7a1b9] feat: limite de débit

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 4 : Publiez la branche avec suivi.
Commande : `git push -u origin feature/rate-limit`
Résultat affiché : branch 'feature/rate-limit' set up to track 'origin/feature/rate-limit'.

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 5 : Ouvrez la PR vers main.
Commande : `gh pr create --title "feat: limite de débit" --body "Ajoute un rate-limit" --base main`
Résultat affiché : https://github.com/upes/devops-api/pull/57

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 6 : La relectrice signale que main a avancé : récupérez les nouveautés.
Commande : `git fetch origin`
Résultat affiché : main -> origin/main

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 7 : Rejouez votre branche sur origin/main.
Commande : `git rebase origin/main`
Résultat affiché : Successfully rebased and updated refs/heads/feature/rate-limit.

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 8 : Mettez à jour la PR en sécurité.
Commande : `git push --force-with-lease`
Résultat affiché : + 2e7a1b9...f08c4d3 feature/rate-limit (forced update)

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 9 : PR approuvée : fusion squash et suppression de la branche.
Commande : `gh pr merge 57 --squash --delete-branch`
Résultat affiché : ✓ Squashed and merged pull request #57

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 10 : Sur main à jour, créez le tag annoté v1.1.0 (message libre).
Commande : `git tag -a v1.1.0 -m "Rate-limit"`

Exercice 15 — Défi final : du clone à la release (niveau 4 · Avancé)
Étape 11 : Publiez le tag : fin du défi.
Commande : `git push origin v1.1.0`
Résultat affiché : * [new tag]  v1.1.0 -> v1.1.0
