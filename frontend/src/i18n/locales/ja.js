export default {
  nav: {
    home: 'ホーム',
    posts: '記事管理',
    users: 'ユーザー',
    settings: '設定',
    profile: 'プロフィール',
    logout: 'ログアウト',
    logoutSuccess: 'ログアウトしました',
    login: 'ログイン',
    register: '登録'
  },
  home: {
    noPosts: '記事が見つかりません。',
    readMore: '詳しく見る'
  },
  posts: {
    title: '記事管理',
    createNew: '新規作成',
    searchPlaceholder: 'タイトルで検索...',
    selected: '{count} 件選択中',
    batch: {
      publish: '公開',
      unpublish: '非公開',
      delete: '削除',
      export: 'エクスポート'
    },
    table: {
      title: 'タイトル',
      author: '作成者',
      status: 'ステータス',
      createdAt: '作成日',
      actions: '操作'
    },
    status: {
      published: '公開済み',
      draft: '下書き'
    },
    filters: {
      allAuthors: 'すべての作成者',
      allStatus: 'すべてのステータス'
    }
  },
  common: {
    save: '保存',
    cancel: 'キャンセル',
    delete: '削除',
    edit: '編集',
    loading: '読み込み中...',
    notFound: 'ページが見つかりません',
    actions: '操作',
    unknown: '不明',
    confirm: '確認',
    confirmation: '確認'
  },
  users: {
    title: 'アカウント管理',
    subtitle: 'ユーザーロールとアカウントの管理',
    addNew: '新規ユーザー追加',
    editUser: 'ユーザー編集',
    username: 'ユーザー名',
    email: 'メールアドレス',
    password: 'パスワード',
    passwordHint: '（変更しない場合は空白のまま）',
    isSuperuser: '管理者権限',
    isActive: '有効なアカウント',
    cannotDemoteSelf: '自分自身の管理者権限を変更することはできません。',
    table: {
      id: 'ID',
      username: 'ユーザー名',
      email: 'メールアドレス',
      role: 'ロール',
      status: 'ステータス',
      admin: '管理者',
      user: 'ユーザー',
      active: '有効',
      inactive: '無効'
    }
  },
  settings: {
    title: 'システム設定',
    subtitle: 'ブログの外観と情報を設定します',
    siteTitle: 'サイトタイトル',
    siteSubtitle: 'サイトのサブタイトル',
    footerText: 'フッターテキスト',
    saving: '保存中...',
    saveSettings: '設定を保存'
  },
  profile: {
    title: 'プロフィール',
    subtitle: 'アカウント情報とパスワードを管理します',
    username: 'ユーザー名',
    usernameHint: 'ユーザー名は変更できません。',
    email: 'メールアドレス',
    changePassword: 'パスワード変更',
    passwordDesc: 'パスワードを変更しない場合は空白のままにしてください。',
    newPassword: '新しいパスワード',
    confirmPassword: '新しいパスワード（確認）',
    updateProfile: 'プロフィールを更新'
  },
  login: {
    title: 'おかえりなさい',
    subtitle: '詳細を入力してサインインしてください',
    username: 'ユーザー名',
    password: 'パスワード',
    signIn: 'サイン-イン',
    signingIn: 'サインイン中...',
    noAccount: 'アカウントをお持ちではありませんか？',
    signUp: 'サインアップ'
  },
  register: {
    title: 'アカウント作成',
    subtitle: 'コミュニティに参加しましょう',
    username: 'ユーザー名',
    email: 'メールアドレス',
    password: 'パスワード',
    confirmPassword: 'パスワード（確認）',
    signUp: 'サインアップ',
    creating: 'アカウント作成中...',
    hasAccount: 'すでにアカウントをお持ちですか？',
    signIn: 'サインイン'
  },
  editor: {
    createTitle: '新規記事作成',
    editTitle: '記事を編集',
    saveDraft: '下書き保存',
    publish: '記事を公開',
    titlePlaceholder: 'タイトルを入力...',
    summaryPlaceholder: '簡単な概要を入力（任意）...',
    contentPlaceholder: '物語を書き始めましょう...',
    titleRequired: 'タイトルを入力してください',
    publishSuccess: '記事を公開しました',
    draftSuccess: '下書きを保存しました'
  },
  postDetail: {
    publishedOn: '公開日',
    editPost: '記事を編集',
    unpublish: '非公開にする',
    publish: '公開する',
    delete: '削除',
    comments: 'コメント',
    noComments: 'コメントはまだありません。最初のコメントを書きましょう！',
    leaveComment: 'コメントを残す',
    commentPlaceholder: '考えを共有しましょう...',
    postComment: 'コメントを投稿',
    loginToComment: 'コメントを残すにはログインしてください。',
    confirmDeleteComment: 'このコメントを削除してもよろしいですか？',
    commentDeleted: 'コメントを削除しました',
    deleteCommentFailed: 'コメントの削除に失敗しました',
    toc: '目次',
    loadMore: 'もっと見る'
  }
};
