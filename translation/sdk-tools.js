(() => {
  const style = document.createElement('style')
  style.textContent = `
    #sdk-feedback { --feedback-panel-top:0px; top:0; z-index:100 }
    #sdk-feedback span { transform:none; letter-spacing:2px }
    @media print { #sdk-feedback { display:none } }
  `
  document.head.append(style)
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
})()
