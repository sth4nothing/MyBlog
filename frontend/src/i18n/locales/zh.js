export default {
  nav: {
    home: '首页',
    posts: '博文管理',
    users: '用户管理',
    settings: '系统设置',
    profile: '个人资料',
    logout: '退出登录',
    logoutSuccess: '已成功退出登录',
    login: '登录',
    register: '注册'
  },
  home: {
    noPosts: '暂无博文，开始创作吧！',
    readMore: '阅读更多'
  },
  posts: {
    title: '博文管理',
    createNew: '新建博文',
    searchPlaceholder: '搜索标题...',
    selected: '已选 {count} 项',
    batch: {
      publish: '发布',
      unpublish: '撤回',
      delete: '删除',
      export: '导出'
    },
    table: {
      title: '标题',
      author: '作者',
      status: '状态',
      createdAt: '创建时间',
      actions: '操作'
    },
    status: {
      published: '已发布',
      draft: '草稿'
    },
    filters: {
      allAuthors: '所有作者',
      allStatus: '所有状态'
    }
  },
  common: {
    save: '保存',
    cancel: '取消',
    delete: '删除',
    edit: '编辑',
    loading: '加载中...',
    notFound: '页面未找到',
    actions: '操作',
    unknown: '未知',
    confirm: '确认',
    confirmation: '确认提示'
  },
  users: {
    title: '账号管理',
    subtitle: '管理用户角色和账号',
    addNew: '添加新用户',
    editUser: '编辑用户',    searchPlaceholder: '搜索用户名或邮箱...',    username: '用户名',
    email: '电子邮箱',
    password: '密码',
    passwordHint: '（留空则保持不变）',
    isSuperuser: '管理员权限',
    isActive: '账号活跃',
    cannotDemoteSelf: '您不能更改自己的管理员权限。',
    table: {
      id: 'ID',
      username: '用户名',
      email: '电子邮箱',
      role: '角色',
      status: '状态',
      admin: '管理员',
      user: '普通用户',
      active: '活跃',
      inactive: '禁用'
    }
  },
  settings: {
    title: '系统设置',
    subtitle: '配置博客的外观和基本信息',
    siteTitle: '网站标题',
    siteSubtitle: '网站副标题',
    footerText: '页脚文字',
    saving: '保存中...',
    saveSettings: '保存设置',
    saveSuccess: '设置保存成功！',
    saveFailed: '保存设置失败'
  },
  profile: {
    title: '个人资料',
    subtitle: '管理您的账户信息和密码',
    username: '用户名',
    usernameHint: '用户名不可更改。',
    email: '电子邮箱',
    changePassword: '修改密码',
    passwordDesc: '如果您不想更改密码，请留空。',
    newPassword: '新密码',
    confirmPassword: '确认新密码',
    updateProfile: '更新资料',
    updateSuccess: '资料更新成功！',
    updateFailed: '更新资料失败',
    passwordMismatch: '两次输入的密码不一致'
  },
  login: {
    title: '欢迎回来',
    subtitle: '请输入您的详细信息以登录',
    username: '用户名',
    password: '密码',
    signIn: '登录',
    signingIn: '登录中...',
    noAccount: '还没有账号？',
    signUp: '立即注册'
  },
  register: {
    title: '创建账号',
    subtitle: '立即加入我们的社区',
    username: '用户名',
    email: '电子邮箱',
    password: '密码',
    confirmPassword: '确认密码',
    signUp: '注册',
    creating: '账号创建中...',
    hasAccount: '已有账号？',
    signIn: '立即登录'
  },
  editor: {
    createTitle: '撰写新博文',
    editTitle: '编辑博文',
    saveDraft: '保存草稿',
    publish: '发布博文',
    titlePlaceholder: '请输入标题...',
    summaryPlaceholder: '请输入简短摘要（可选）...',
    contentPlaceholder: '开始创作你的故事...',
    titleRequired: '请输入标题',
    publishSuccess: '博文发布成功',
    draftSuccess: '草稿保存成功',
    saveFailed: '保存博文失败',
    unsavedChanges: '您有未保存的更改。确定要离开吗？'
  },
  postDetail: {
    publishedOn: '发布于',
    editPost: '编辑博文',
    unpublish: '撤回发布',
    publish: '发布',
    delete: '删除',
    comments: '评论',
    noComments: '暂无评论。来发表第一条评论吧！',
    leaveComment: '发表评论',
    commentPlaceholder: '谈谈你的看法...',
    postComment: '发表评论',
    loginToComment: '请登录后发表评论。',
    confirmDeleteComment: '确定要删除这条评论吗？',
    commentDeleted: '评论已删除',
    deleteCommentFailed: '删除评论失败',
    toc: '目录',
    loadMore: '加载更多'
  }
};
