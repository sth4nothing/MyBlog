export default {
  nav: {
    home: 'Accueil',
    posts: 'Articles',
    users: 'Utilisateurs',
    settings: 'Paramètres',
    profile: 'Profil',
    logout: 'Déconnexion',
    logoutSuccess: 'Déconnexion réussie',
    login: 'Connexion',
    register: 'S\'inscrire'
  },
  home: {
    noPosts: 'Aucun article trouvé.',
    readMore: 'Lire la suite'
  },
  posts: {
    title: 'Gérer les articles',
    createNew: 'Nouvel article',
    searchPlaceholder: 'Rechercher par titre...',
    selected: '{count} sélectionné(s)',
    batch: {
      publish: 'Publier',
      unpublish: 'Dépublier',
      delete: 'Supprimer',
      export: 'Exporter'
    },
    table: {
      title: 'Titre',
      author: 'Auteur',
      status: 'Statut',
      createdAt: 'Créé le',
      actions: 'Actions'
    },
    status: {
      published: 'Publié',
      draft: 'Brouillon'
    },
    filters: {
      allAuthors: 'Tous les auteurs',
      allStatus: 'Tous les statuts'
    }
  },
  common: {
    save: 'Enregistrer',
    cancel: 'Annuler',
    delete: 'Supprimer',
    edit: 'Modifier',
    loading: 'Chargement...',
    notFound: 'Page non trouvée',
    actions: 'Actions',
    unknown: 'Inconnu',
    confirm: 'Confirmer',
    confirmation: 'Confirmation'
  },
  users: {
    title: 'Gestion des comptes',
    subtitle: 'Gérer les rôles et les comptes des utilisateurs',
    addNew: 'Ajouter un utilisateur',
    editUser: 'Modifier l\'utilisateur',
    username: 'Nom d\'utilisateur',
    email: 'Email',
    password: 'Mot de passe',
    passwordHint: '(Laisser vide pour conserver l\'actuel)',
    isSuperuser: 'Est administrateur',
    isActive: 'Est actif',
    cannotDemoteSelf: 'Vous ne pouvez pas modifier votre propre rôle d\'administrateur.',
    table: {
      id: 'ID',
      username: 'Utilisateur',
      email: 'Email',
      role: 'Rôle',
      status: 'Statut',
      admin: 'Admin',
      user: 'Utilisateur',
      active: 'Actif',
      inactive: 'Inactif'
    }
  },
  settings: {
    title: 'Paramètres du site',
    subtitle: 'Configurer l\'apparence et les informations de votre blog',
    siteTitle: 'Titre du site',
    siteSubtitle: 'Sous-titre du site',
    footerText: 'Texte du pied de page',
    saving: 'Enregistrement...',
    saveSettings: 'Enregistrer les paramètres'
  },
  profile: {
    title: 'Mon profil',
    subtitle: 'Gérer vos informations de compte et votre mot de passe',
    username: 'Nom d\'utilisateur',
    usernameHint: 'Le nom d\'utilisateur ne peut pas être modifié.',
    email: 'Email',
    changePassword: 'Changer le mot de passe',
    passwordDesc: 'Laissez vide si vous ne souhaitez pas changer votre mot de passe.',
    newPassword: 'Nouveau mot de passe',
    confirmPassword: 'Confirmer le nouveau mot de passe',
    updateProfile: 'Mettre à jour le profil'
  },
  login: {
    title: 'Bon retour',
    subtitle: 'Veuillez entrer vos coordonnées pour vous connecter',
    username: 'Nom d\'utilisateur',
    password: 'Mot de passe',
    signIn: 'Se connecter',
    signingIn: 'Connexion...',
    noAccount: 'Vous n\'avez pas de compte ?',
    signUp: 'S\'inscrire'
  },
  register: {
    title: 'Créer un compte',
    subtitle: 'Rejoignez notre communauté dès aujourd\'hui',
    username: 'Nom d\'utilisateur',
    email: 'Email',
    password: 'Mot de passe',
    confirmPassword: 'Confirmer le mot de passe',
    signUp: 'S\'inscrire',
    creating: 'Création du compte...',
    hasAccount: 'Vous avez déjà un compte ?',
    signIn: 'Se connecter'
  },
  editor: {
    createTitle: 'Créer un nouvel article',
    editTitle: 'Modifier l\'article',
    saveDraft: 'Enregistrer le brouillon',
    publish: 'Publier l\'article',
    titlePlaceholder: 'Entrez le titre de l\'article...',
    summaryPlaceholder: 'Entrez un bref résumé (facultatif)...',
    contentPlaceholder: 'Commencez à écrire votre histoire...',
    titleRequired: 'Veuillez entrer un titre',
    publishSuccess: 'Article publié avec succès',
    draftSuccess: 'Brouillon mis à jour avec succès'
  },
  postDetail: {
    publishedOn: 'Publié le',
    editPost: 'Modifier l\'article',
    unpublish: 'Dépublier',
    publish: 'Publier',
    delete: 'Supprimer',
    comments: 'Commentaires',
    noComments: 'Pas encore de commentaires. Soyez le premier à commenter !',
    leaveComment: 'Laisser un commentaire',
    commentPlaceholder: 'Quelles sont vos pensées ?',
    postComment: 'Poster le commentaire',
    loginToComment: 'Connectez-vous pour laisser un commentaire.',
    confirmDeleteComment: 'Êtes-vous sûr de vouloir supprimer ce commentaire ?',
    commentDeleted: 'Commentaire supprimé',
    deleteCommentFailed: 'Échec de la suppression du commentaire',
    toc: 'Table des matières',
    loadMore: 'Charger plus'
  }
};
