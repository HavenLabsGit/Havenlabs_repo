;; -------------------------------------------------------------------------
;; Org-Roam Setup for Personal Knowledge Management
;; -------------------------------------------------------------------------
;; Set up Org-roam directory and various configurations

;; Set the default location for Org files
(setq org-directory "~/Nextcloud/Documents/org/")

(setq org-roam-directory (file-truename "~/Nextcloud/Haven/Personal Resources/7. Intellectual/Org_roam_notes/"))
(setq find-file-visit-truename t
      org-roam-db-autosync-mode t
      org-roam-complete-everywhere t)

;; Display Org-roam buffer in a split window
(add-to-list 'display-buffer-alist
             '("\\*org-roam\\*"
               (display-buffer-in-direction)
               (direction . right)
               (window-width . 0.33)
               (window-height . fit-window-to-buffer)))

;; Org-roam templates for different types of notes
(setq org-roam-capture-templates
      '(("d" "default" plain "%?"
         :target (file+head "%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n") :unnarrowed t)
        ("p" "permaculture" plain "%?"
         :target (file+head "~/Nextcloud/Haven/Personal Resources/7. Intellectual/Org_roam_notes/PDC_notes/%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n#+filetags: draft: %^g") :unnarrowed t)
        ("w" "work" plain "%?"
         :target (file+head "FleetingNotes/%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n") :unnarrowed t)
        ("P" "personal" plain "%?"
         :target (file+head "Inbox/%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n#+filetags: %^g \n") :unnarrowed t)
        ("d" "Needs Yields" plain "%?"
         :target (file+head "~/Nextcloud/Haven/Personal Resources/7. Intellectual/Org_roam_notes/Needs_yields/%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n#+filetags: draft: %^g") :unnarrowed t)
        ("t" "Needs Yields" plain "%?"
         :target (file+head "~/Nextcloud/Haven/Personal Resources/7. Intellectual/Org_roam_notes/test/%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n#+filetags: draft: %^g") :unnarrowed t)
        ("b" "Bio-Dome Power" plain "%?"
         :target (file+head "~/Nextcloud/Haven/Personal Resources/7. Intellectual/Org_roam_notes/bio_power/%<%Y%m%d%H%M%S>-${slug}.org"
                            "#+title: ${title}\n#+filetags: draft: %^g") :unnarrowed t)))

;; -------------------------------------------------------------------------
;; Custom Org-Roam Node Insertion Function
;; -------------------------------------------------------------------------
;; Insert Org-roam node immediately without going to the node
(defun org-roam-node-insert-immediate (arg &rest args)
  (interactive "P")
  (let ((args (cons arg args))
        (org-roam-capture-templates (list (append (car org-roam-capture-templates)
                                                  '(:immediate-finish t)))))
    (apply #'org-roam-node-insert args)))

;; Keybinding for inserting Org-roam node immediately
(map! :leader
      :desc "Insert node without going to node"
      "n r I" #'org-roam-node-insert-immediate)

;; -------------------------------------------------------------------------
;; Org-Roam UI for Visualizing and Browsing Org-Roam Notes
;; -------------------------------------------------------------------------
(use-package! org-roam-ui
  :after org-roam
  :config
  (setq org-roam-ui-sync-theme t
        org-roam-ui-follow t
        org-roam-ui-update-on-save t
        org-roam-ui-open-on-start t))

;; -------------------------------------------------------------------------
;; Org Mode Settings
;; -------------------------------------------------------------------------
(setq org-agenda-files '("~/Nextcloud/Documents/org"))  ;; Define where Org agenda will look for files

;; Record timestamp when a TODO item is marked as done
(setq org-log-done 'time)

;; Follow links within Org files
(setq org-return-follows-link t)

;; Associate all Org files with Org mode
(add-to-list 'auto-mode-alist '("\\.org\\'" . org-mode))

;; Enable indentation in Org mode
(add-hook 'org-mode-hook 'org-indent-mode)

;; Hide emphasis markers such as '*' for bold
(setq org-hide-emphasis-markers t)

;; Wrap lines in Org mode for easier reading
(add-hook 'org-mode-hook 'visual-line-mode)

;; Customize header levels in Org mode
(custom-set-faces
 '(org-level-1 ((t (:inherit outline-1 :height 1.5))))
 '(org-level-2 ((t (:inherit outline-2 :height 1.3))))
 '(org-level-3 ((t (:inherit outline-3 :height 1.2))))
 '(org-level-4 ((t (:inherit outline-4 :height 1.1))))
 '(org-level-5 ((t (:inherit outline-5 :height 1.0))))
 )

;; Org capture templates for quick note-taking
(setq org-capture-templates
      '(("j" "Work Log Entry"
         entry (file+datetree "~/Nextcloud/Documents/org/work-log.org")
         "* %?"
         :empty-lines 0)))

;; Org agenda
(after! org
  (setq org-agenda-files '("~/Nextcloud/Documents/org/agenda/agenda.org")))

;; Enable time stamping
(setq org-log-done t)


;; Option 2: Globally
(with-eval-after-load 'org (global-org-modern-mode))

(use-package org-modern
  :ensure t
  :config
  (global-org-modern-mode)
  (setq org-modern-agenda t)  ;; Enable Org Modern in agenda view
  (setq org-modern-todo-style 'emoji)  ;; Use emoji for TODO keywords
  (setq org-modern-hide-stars t)  ;; Hide stars in Org buffers
  (setq org-modern-hide-leading-stars t)  ;; Hide leading stars in agenda view
  (setq org-modern-fontify t))  ;; Enable fontification for Org mode
(setq org-modern-todo-keyword-faces
      '(("TODO" . (:foreground "#fb4934e9" :weight bold))
        ("DONE" . (:foreground "#00ff00" :weight bold))
        ("WAITING" . (:foreground "#ff9900" :weight bold))))
(setq org-modern-agenda-date-format 'long)  ;; Date format, e.g., "Tuesday, December 30"


;; Enable olivetti mode in org-agenda
(after! org
  (add-hook 'org-agenda-mode-hook #'olivetti-mode))

;; Optional: Customize olivetti mode
(after! olivetti)
(setq olivetti-body-width 120)
(setq olivetti-min-body-width 80)


;; (setq                          ;
;;  ;; org-fancy-priorities-list '("[A]" "[B]" "[C]")
;;  ;;org-fancy-priorities-list '("❗" "[B]" "[C]")
;;  org-fancy-priorities-list '("🟥" "🟧" "🟨")
;;  org-priority-faces
;;  '((?A :foreground "#ff6c6b" :weight bold)
;;    (?B :foreground "#98be65" :weight bold)
;;    (?C :foreground "#c678dd" :weight bold))
;;  org-agenda-block-separator 8411)

;; (setq org-agenda-custom-commands
;;       '(("v" "A better agenda view"
;;          ((tags "PRIORITY=\"A\""
;;                 ((org-agenda-skip-function '(org-agenda-skip-entry-if 'todo 'done))
;;                  (org-agenda-overriding-header "High-priority unfinished tasks:")))
;;           (tags "PRIORITY=\"B\""
;;                 ((org-agenda-skip-function '(org-agenda-skip-entry-if 'todo 'done))
;;                  (org-agenda-overriding-header "Medium-priority unfinished tasks:")))
;;           (tags "PRIORITY=\"C\""
;;                 ((org-agenda-skip-function '(org-agenda-skip-entry-if 'todo 'done))
;;                  (org-agenda-overriding-header "Low-priority unfinished tasks:")))
;;           (tags "customtag"
;;                 ((org-agenda-skip-function '(org-agenda-skip-entry-if 'todo 'done))
;;                  (org-agenda-overriding-header "Tasks marked with customtag:")))

;;           (agenda "")
;;           (alltodo "")))))

;; (use-package org-super-agenda
;;   :after org-agenda
;;   :custom-face
;;   (org-super-agenda-header ((default (:inherit propositum-agenda-heading))))

;;   :init
;;   (setq org-agenda-skip-scheduled-if-done t
;;         org-agenda-skip-deadline-if-done t
;;         org-agenda-include-deadlines t
;;         org-agenda-block-separator nil
;;         org-agenda-compact-blocks t
;;         org-agenda-start-day nil ;; i.e. today
;;         org-agenda-span 1
;;         org-agenda-start-on-weekday nil)
;;   (setq org-agenda-custom-commands
;;         '(("c" "Super view"
;;            ((agenda "" ((org-agenda-overriding-header "")
;;                         (org-super-agenda-groups
;;                          '((:name "Today"
;;                             :time-grid t
;;                             :date today
;;                             :order 1)))))
;;             (alltodo "" ((org-agenda-overriding-header "")
;;                          (org-super-agenda-groups
;;                           '((:log t)
;;                             (:name #(" due this week\n" 0 1 (rear-nonsticky t display (raise -0.24) font-lock-face (:family "Material Icons" :height 1.2) face (:family "Material Icons" :height 1.2)))
;;                              :deadline past)
;;                             (:name "Important"
;;                              :priority "A"
;;                              :order 6)
;;                             (:name "Due soon"
;;                              :deadline future)
;;                             (:name "Due Today"
;;                              :deadline today
;;                              :order 2)
;;                             (:name "Scheduled Soon"
;;                              :scheduled future
;;                              :order 8)
;;                             (:name "Overdue"
;;                              :deadline past
;;                              :order 7)
;;                             (:name "Meetings"
;;                              :and (:todo "MEET" :scheduled future)
;;                              :order 10)
;;                             (:discard (:not (:todo "TODO")))))))))))
;;   :config
;;   (org-super-agenda-mode))

;; (setq org-agenda-category-icon-alist
;;
;;       `(("Work" ,(list (all-the-icons-faicon "graduation-cap" :height 0.8)) nil nil :ascent center)
;;         ("Home" ,(list (all-the-icons-faicon "home" :v-adjust 0.005)) nil nil :ascent center)
;;         ("Important" ,(list (all-the-icons-faicon "youtube-play" :height 0.9)) nil nil :ascent center)
;;         ("Bard.p" ,(list (all-the-icons-faicon "music" :height 0.9)) nil nil :ascent center)
;;         ("Stories.s" ,(list (all-the-icons-faicon "book" :height 0.9)) nil nil :ascent center)
;;         ("Author.p" ,(list (all-the-icons-faicon "pencil" :height 0.9)) nil nil :ascent center)
;;         ("Gamedev.s" ,(list (all-the-icons-faicon "gamepad" :height 0.9)) nil nil :ascent center)
;;         ("Knowledge.p" ,(list (all-the-icons-faicon "database" :height 0.8)) nil nil :ascent center)
;;         ("Personal.p" ,(list (all-the-icons-material "person" :height 0.9)) nil nil :ascent center)
;;         ))

;; set up org mobile
(setq org-mobile-directory "~/Nextcloud/Documents/org/org_mobile/")
(setq org-mobile-inbox-for-pull "~/Nextcloud/Documents/org/org_mobile/org_mobile.org")
;; Ricing org agenda
(setq org-agenda-current-time-string "")
(setq org-agenda-time-grid '((daily) () "" ""))

(setq org-agenda-prefix-format '(
                                 (agenda . "  %?-2i %t ")
                                 (todo . " %i %-12:c")
                                 (tags . " %i %-12:c")
                                 (search . " %i %-12:c")))

;; Org download
(require 'org-download)

;; Drag-and-drop to `dired`
(add-hook 'dired-mode-hook 'org-download-enable)
(add-hook 'org-mode-hook
          (lambda ()
            (font-lock-add-keywords nil
                                    '(("\\<\\red\\>" . '(:foreground "red"))))))



(after! projectile
  (setq projectile-project-search-path '("~/Nextcloud/Programming"))
  (setq projectile-project-search-path '("~/Nextcloud/Programming/Ruby")))
