// Use the pinned Writerside layout classes for the two entry points.
(() => {
  const style = document.createElement('style')
  style.textContent = `
    #sdk-search { display:flex; align-items:center; gap:8px; height:32px; box-sizing:border-box;
      border:1px solid #ffffff40; border-radius:6px; padding:0 8px; color:#ffffffa6;
      background:transparent; width:100%; cursor:text; font:14px/20px system-ui }
    @media (min-width:1001px) { .wh-header .wh-header__download { min-width:233.22px } }
    #sdk-search:hover { border-color:#ffffff90 }
    #sdk-search .search__shortcut { margin-left:auto }
    #sdk-modal { width:min(680px,92vw); padding:0; border:1px solid #8886; border-radius:12px;
      background:Canvas; color:CanvasText; color-scheme:light dark; top:10vh; margin:0 auto;
      box-shadow:0 10px 44px #0004; font:16px/1.6 system-ui }
    #sdk-modal::backdrop { background:#0006 }
    #sdk-modal form { display:flex; padding:12px; border-bottom:1px solid #8885 }
    #sdk-modal input { flex:1; min-width:0; color:inherit; background:none; border:none;
      outline:none; font:inherit; padding:4px 8px }
    #sdk-modal button { background:none; border:none; cursor:pointer; color:inherit; font:inherit }
    #sdk-modal section { max-height:60vh; overflow:auto; overflow-wrap:anywhere }
    #sdk-modal a { display:block; padding:12px 20px; color:inherit; text-decoration:none }
    #sdk-modal a:hover,#sdk-modal a.current { background:#307fff24 }
    #sdk-modal small { display:block; opacity:.8 }
    #sdk-modal p { margin:16px 20px }
    #sdk-feedback { --feedback-panel-top:0px; top:0; z-index:100 }
    #sdk-feedback span { transform:none; letter-spacing:2px }
    @media print { #sdk-feedback,#sdk-search { display:none } }
  `
  document.head.append(style)
  const modal = document.createElement('dialog')
  modal.id = 'sdk-modal'
  modal.setAttribute('aria-label', '搜索中文文档')
  modal.innerHTML = `<form><input type="search" aria-label="搜索中文文档" placeholder="搜索中文文档或 API" maxlength="160" autofocus>
    <button type="button" aria-label="关闭搜索">✕</button></form><section aria-live="polite"></section>`
  document.body.append(modal)
  const input = modal.querySelector('input')
  const results = modal.querySelector('section')
  const normalize = text => text.normalize('NFKC').toLowerCase()
  let pending, pages, selected
  function message(text) {
    const p = document.createElement('p')
    p.textContent = text
    results.replaceChildren(p)
  }
  async function load() {
    const response = await fetch('sdk-search.bin', {cache:'no-cache'})
    if (!response.ok) throw Error(response.status)
    const stream = response.body.pipeThrough(new DecompressionStream('gzip'))
    const records = await new Response(stream).json()
    return records.map(([url,title,text]) => ({url,title,text,key:normalize(title),body:normalize(text)}))
  }
  function render() {
    const query = normalize(input.value.trim())
    if (!query) return message('输入关键词搜索全文，使用 ↑ ↓ 选择，按 Enter 打开。')
    if (!pages) return message('正在加载中文索引…')
    const terms = query.split(/\s+/)
    const hits = []
    for (const page of pages) {
      if (!terms.every(t => page.key.includes(t) || page.body.includes(t))) continue
      const score = page.key === query ? 4 : page.key.startsWith(query) ? 3 :
        page.key.includes(query) ? 2 : terms.some(t => page.key.includes(t)) ? 1 : 0
      hits.push({page,score})
    }
    if (!hits.length) return message('没有找到相关文档，请尝试其他关键词。')
    results.replaceChildren()
    selected = 0
    for (const {page} of hits.sort((a,b) => b.score-a.score).slice(0,75)) {
      const link = document.createElement('a')
      link.href = page.url
      link.textContent = page.title
      const snippet = document.createElement('small')
      const offset = Math.max(0, page.body.indexOf(terms[0])-32)
      snippet.textContent = (offset ? '…' : '') + page.text.slice(offset,offset+120)
      link.append(snippet)
      results.append(link)
    }
    results.firstChild.classList.add('current')
    results.scrollTop = 0
  }
  async function open() {
    if (!modal.open) modal.showModal()
    input.focus()
    input.select()
    render()
    if (pages) return
    try {
      pages = await (pending ??= load())
      render()
    } catch {
      pending = null
      message('索引加载失败，请使用新版浏览器并重新打开搜索。')
    }
  }
  modal.querySelector('button').onclick = () => modal.close()
  modal.onclick = event => { if (event.target === modal) modal.close() }
  modal.querySelector('form').onsubmit = event => {
    event.preventDefault()
    results.querySelector('.current')?.click()
  }
  input.oninput = render
  input.onkeydown = event => {
    if (event.key === 'Escape' && !event.isComposing) {
      event.preventDefault()
      modal.close()
      return
    }
    const current = results.querySelector('.current')
    if (event.isComposing || !current || !['ArrowDown','ArrowUp'].includes(event.key)) return
    event.preventDefault()
    current.classList.remove('current')
    const count = results.children.length
    selected = (selected + (event.key === 'ArrowDown' ? 1 : -1) + count) % count
    results.children[selected].classList.add('current')
    results.children[selected].scrollIntoView({block:'nearest'})
  }
  document.addEventListener('keydown', event => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault()
      open()
    }
  }, true)

  const panel = document.createElement('div')
  panel.id = 'sdk-feedback'
  panel.className = 'feedback-side-panel'
  panel.innerHTML = '<button class="feedback-side-panel__trigger" title="在 GitHub 上反馈此页（公开）"><span class="feedback-side-panel__trigger-text">反馈</span></button>'
  panel.firstChild.onclick = () => {
    const url = new URL('https://github.com/T-miracle/intellij-sdk-docs/issues/new')
    url.searchParams.set('title', '文档反馈 · ' + (document.querySelector('h1')?.textContent || document.title).trim())
    url.searchParams.set('body', '文档页面：' + location.origin + location.pathname + location.hash + '\n\n问题描述及修改建议：\n')
    window.open(url, '_blank', 'noopener,noreferrer')
  }
  document.body.append(panel)
  const slot = document.createElement('div')
  const compact = matchMedia('(max-width: 1000px)')
  function size() {
    slot.className = 'wh-header__search' + (compact.matches ? ' wh-header__search--compact' : '')
    slot.innerHTML = compact.matches
      ? '<button class="wh-header__search-button" style="background:none;border:0;color:white;width:40px;height:40px;cursor:pointer" aria-label="搜索"><svg viewBox="0 0 24 24" width="24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10" cy="10" r="7"/><path d="M15 15L21 21"/></svg></button>'
      : '<button id="sdk-search" aria-label="搜索" aria-keyshortcuts="Control+K Meta+K">搜索<span class="search__shortcut"><kbd class="search__shortcut-key">' +
        (/Mac/.test(navigator.platform) ? '⌘' : 'Ctrl') + '</kbd><kbd class="search__shortcut-key">K</kbd></span></button>'
    slot.firstChild.onclick = open
  }
  size()
  compact.addEventListener('change', size)
  function mount() {
    const divider = document.querySelector('.wh-header__divider')
    if (divider && !slot.isConnected) divider.after(slot)
  }
  new MutationObserver(mount).observe(document.body, {childList:true,subtree:true})
  mount()
})()
